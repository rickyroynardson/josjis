#include <iostream>
#include <fstream>

struct Item
{
    int count;
    int value;

    bool operator>(const Item &other) const
    {
        if (count != other.count)
        {
            return count > other.count;
        }
        return value > other.value;
    }
};

int main()
{
    std::unordered_map<int, int> freq;
    std::ifstream in("input.txt");
    if (!in)
    {
        std::cerr << "failed to open input.txt\n";
        return 1;
    }

    int num;
    while (in >> num)
    {
        ++freq[num];
    }

    long long result = 1;

    std::priority_queue<Item, std::vector<Item>, std::greater<Item>> heap;
    for (const auto &[n, c] : freq)
    {
        if (heap.size() < 3)
        {
            heap.push({c, n});
        }
        else if (c > heap.top().count)
        {
            heap.pop();
            heap.push({c, n});
        }
    }

    while (!heap.empty())
    {
        result *= heap.top().value;
        heap.pop();
    }

    std::cout << "result: " << result << '\n';
    return 0;
}