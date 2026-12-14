exec(open('/tmp/review_a/extra.py').read())
import subprocess
for args, lab in ((['9'],'all9'),(['10'],'all10'),(['11'],'all11'),(['-m5','16'],'m5_16'),(['-m5','17'],'m5_17'),(['-m5','18'],'m5_18'),(['-m5','19'],'m5_19'),(['-m5','20'],'m5_20')):
    out = subprocess.run(['/home/claude/bin_plantri','-a']+args,capture_output=True,text=True).stdout.split('\n')
    run(out, True, lab); sys.stdout.flush()
