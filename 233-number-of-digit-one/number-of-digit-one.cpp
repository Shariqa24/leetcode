class Solution {
public:
   int countDigitOne(int n) {
    long long count = 0;
    for (long long m = 1; m <= n; m *= 10) {
        long long high = n / (m * 10);
        long long cur = (n / m) % 10;
        long long low = n % m;
        if (cur == 0) count += high * m;
        else if (cur == 1) count += high * m + low + 1;
        else count += (high + 1) * m;
    }
    return count;
}

};