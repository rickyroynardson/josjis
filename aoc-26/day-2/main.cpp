#include <iostream>
#include <fstream>
#include <string_view>

int main()
{
    const std::string_view colors = "roygbv";
    const auto n = colors.size();

    std::ifstream in("input.txt");
    if (!in)
    {
        std::cerr << "failed to open input.txt\n";
        return 1;
    }

    std::size_t current = 0;
    std::size_t result = 0;

    for (char color; in >> color;)
    {
        const auto target = colors.find(color);
        if (target == std::string_view::npos)
        {
            std::cerr << "invalid color: " << color << '\n';
            return 1;
        }

        const auto distance = (target + n - current) % n;
        result += (distance == 0 ? n : distance);
        current += target;
    }

    std::cout << "result: " << result << '\n';
}