.PHONY: validate test package install uninstall clean

validate:
	./scripts/validate.sh

test:
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

package: validate test
	./scripts/package.sh

install:
	./scripts/install.sh

uninstall:
	./scripts/install.sh --uninstall

clean:
	python3 -c "from pathlib import Path; [Path('dist/'+n).unlink(missing_ok=True) for n in ('agentic-software-engineering.zip','agentic-software-engineering.zip.sha256')]"
