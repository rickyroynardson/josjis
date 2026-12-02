#include <array>
#include <fstream>
#include <iostream>
#include <string_view>

int main()
{
    constexpr char palette[] = "roygbv";
    constexpr auto n = sizeof(palette) - 1;
    const std::string_view colors{palette, n};
    std::array<std::size_t, n> freq{};
    std::ifstream in("input.txt");
    if (!in)
    {
        std::cerr << "failed to open input.txt\n";
        return 1;
    }

    std::size_t remaining = 0;
    for (char color; in >> color;)
    {
        const auto index = colors.find(color);
        if (index == std::string_view::npos)
        {
            std::cerr << "invalid color: " << color << '\n';
            return 1;
        }
        ++freq[index];
        ++remaining;
    }

    std::size_t current = 0;
    std::size_t result = 0;

    for (; remaining > 0; --remaining)
    {
        for (std::size_t distance = 0; distance < n; ++distance)
        {
            const auto target = (current + n - distance) % n;
            if (freq[target] > 0)
            {
                --freq[target];
                result += n - distance;
                current = target;
                break;
            }
        }
    }

    std::cout << "result: " << result << '\n';
}
