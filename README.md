# linux-fstab-escape

Escape spaces and tabs in a Linux fstab mount path.

Pass a quoted path or pipe a single line. Prints one escaped field without writing to /etc/fstab.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-fstab-escape.py /mnt/media
```

```text
/mnt/media
```

## Test

Run `python3 test_cli.py` to check the command line examples.
