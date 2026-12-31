NAME := search_and_trade_artifacts
VERSION := $(shell sed -n 's/^version="\(.*\)"/\1/p' descriptor.mod)

# The main checkout, which is different from the current directory in a git worktree
MAIN_DIR := $(patsubst %/.git,%,$(shell git rev-parse --path-format=absolute --git-common-dir))

.PHONY: tiger
tiger:
	ck3-tiger --no-color . > ck3-tiger.out
	cat ck3-tiger.out

.PHONY: update-deps
update-deps:
	rsync -r --exclude=CHANGELOG.md --exclude=descriptor.mod ../vls/* .

.PHONY: build
build: clean
	mkdir -p tmp/$(NAME)
	rsync -r --exclude=".*" --exclude=tmp --exclude=images --exclude=misc --exclude=Makefile --exclude=description.txt --exclude=LICENSE.md --exclude=ck3-tiger.conf . tmp/$(NAME)
	cp descriptor.mod tmp/$(NAME).mod
	echo "path=\"mod/$(NAME)\"" >> tmp/$(NAME).mod
	cd tmp && zip -r $(NAME)-$(VERSION).zip . && cd ..
ifneq ($(MAIN_DIR),$(CURDIR))
	# Copy the build to the main checkout, where the game loads it from
	mkdir -p "$(MAIN_DIR)/tmp/$(NAME)"
	rsync -r --delete tmp/$(NAME)/ "$(MAIN_DIR)/tmp/$(NAME)/"
endif

.PHONY: clean
clean:
	rm -rf tmp
	rm -f ck3-tiger.out

.PHONY: thumbnail
thumbnail:
	convert images/D_v_aist.jpg -crop 920x920+25+505 +repage -resize 512x512^ -gravity center -extent 512x512^ thumbnail.png

.PHONY: update-version
update-version:
	sed -i 's/$(VERSION)/$(NEW_VERSION)/g' descriptor.mod
