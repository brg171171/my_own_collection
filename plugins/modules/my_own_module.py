#!/usr/bin/python
# SPDX-License-Identifier: GPL-3.0-or-later

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Create or update a UTF-8 text file
version_added: "1.0.0"
description:
  - Ensure a regular file contains exactly the requested UTF-8 text.
  - The parent directory must already exist.
  - The destination itself must not be a symbolic link.
options:
  path:
    description: Absolute path on the managed host.
    type: path
    required: true
  content:
    description: Exact text to write. A final newline is not added automatically.
    type: str
    required: true
attributes:
  check_mode:
    description: Predict whether the file would change without writing it.
    support: full
author:
  - Boris Gorelik (@brg171171)
'''

EXAMPLES = r'''
- name: Write a greeting
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/collection-example.txt
    content: |
      Hello from Ansible!
'''

RETURN = r'''
path:
  description: Absolute destination path.
  type: str
  returned: success
  sample: /tmp/collection-example.txt
'''

import os
import stat
import tempfile

from ansible.module_utils.basic import AnsibleModule


def main():
    module = AnsibleModule(
        argument_spec={
            "path": {"type": "path", "required": True},
            "content": {"type": "str", "required": True},
        },
        supports_check_mode=True,
    )
    path = module.params["path"]
    wanted = module.params["content"].encode("utf-8")
    if not os.path.isabs(path) or not os.path.isdir(os.path.dirname(path)):
        module.fail_json(msg="Use an absolute path with an existing parent directory.", path=path)

    try:
        try:
            dest_stat = os.lstat(path)
        except FileNotFoundError:
            dest_stat = None
        if dest_stat is not None:
            if not stat.S_ISREG(dest_stat.st_mode):
                module.fail_json(msg="Destination is not a regular file.", path=path)
            if dest_stat.st_size == len(wanted):
                with open(path, "rb") as current:
                    if current.read() == wanted:
                        module.exit_json(changed=False, path=path)
        if module.check_mode:
            module.exit_json(changed=True, path=path)

        with tempfile.NamedTemporaryFile(dir=module.tmpdir, delete=False) as tmp:
            module.add_cleanup_file(tmp.name)
            tmp.write(wanted)
        module.atomic_move(tmp.name, path)
    except OSError as exc:
        module.fail_json(msg="Cannot update file: %s" % exc, path=path)
    module.exit_json(changed=True, path=path)


if __name__ == "__main__":
    main()
