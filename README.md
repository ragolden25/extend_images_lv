# Extend Images Logical Volume Role

This repository contains an Ansible playbook and role to automatically detect unpartitioned free space on a disk (e.g. /dev/vda), create a new partition, and extend an existing logical volume named `images`.

## Usage

Run the playbook with:

```bash
ansible-playbook -i your_inventory.ini extend_images_lv.yml
```

Ensure your inventory points to a host with a disk that has unpartitioned space (GPT partitioned). Update `defaults/main.yml` to specify the target VG and LV names.

## Requirements

- Ansible 7.7.0-1
- Ansible-core 2.14.18-1
- Jinja2 3.1.6
- Python 3.9+
- `community.general` collection

## Role Behavior

1. Runs `parted` to detect free regions.
2. Parses free space using a custom `filter_plugins/extract_free_regions.py`.
3. Selects the largest free region.
4. Creates a partition, adds it to the volume group, extends the logical volume, and resizes the XFS filesystem.

## Development Issues Encountered

- Complex Jinja2 templating caused frequent `template error` exceptions due to improper data filtering and coercion.
- `community.general.dict_kv` and `items2dict` filters had limitations and compatibility issues with Ansible-core 2.14.
- `parted` outputs required careful parsing to distinguish valid free space.
- Some operations failed due to unaligned partition boundaries, requiring `end - 0.01` adjustments.
- Collection version conflicts (multiple `community.general` versions installed) led to misbehavior in plugin resolution.

## Notes

- Requires root (`become: true`) access.
- Designed to work on RHEL 8 and 9 systems.
