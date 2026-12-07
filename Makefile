default: distant


distant:
         rsync -rzvh --update --exclude-from=ExclusionRsync /Users/groueix/Dropbox/website/ imagine:www
