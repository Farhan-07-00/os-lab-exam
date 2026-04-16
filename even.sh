
n=${1:-}
if [ -z "$n" ]; then
    echo "Enter n:"
    read n
fi

if ! [[ "$n" =~ ^[0-9]+$ ]]; then
    echo "Error: Please enter a positive integer"
    exit 1
fi

echo "Even numbers from 1 to $n:"
for ((i=2; i<=n; i+=2)); do
    echo $i
done