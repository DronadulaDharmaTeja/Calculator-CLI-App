import subprocess

# Run calculator with piped input
process = subprocess.Popen(
    ['python', 'calculator.py'],
    stdin=subprocess.PIPE,
    text=True
)

# Send input
inputs = '+\n34\n5\nexit\n'
process.communicate(input=inputs)
