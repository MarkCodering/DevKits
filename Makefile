.PHONY: validate test package clean

validate:
	./scripts/validate.sh

test:
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

package: validate test
	./scripts/package.sh

clean:
	python3 -c "from pathlib import Path; p=Path('dist/agentic-software-engineering.zip'); p.unlink(missing_ok=True)"
