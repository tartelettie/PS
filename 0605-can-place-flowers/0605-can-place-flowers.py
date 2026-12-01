class Solution:
    def canPlaceFlowers(self, flower: list[int], n: int) -> bool:
        if n == 0:
            return True
        if len(flower) == 1:
            return True if flower[0] == 0 else False


        cnt = 0

        if flower[0] == 0 and flower[1] == 0:
            flower[0] = 1
            cnt += 1
        if flower[-1] == 0 and flower[-2] == 0:
            flower[-1] = 1
            cnt += 1
        
        for i in range(1, len(flower)-1):
            if cnt >= n:
                return True
            # i가 1 이상일 때
            if flower[i] == 0 and flower[i-1] == 0 and flower[i+1] == 0:
                flower[i] = 1
                cnt += 1
        if  cnt >= n:
            return True
        else:
            return False
            


        