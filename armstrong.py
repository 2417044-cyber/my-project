#8)Check whether the entered number is armstrong or not
n=int(input("enter any number:"));

c=n;
s=0;
while(n>0):

    r=n%10;
    s=s+(r*r*r);
    n=n//10;

if(c==s):

    print("\n armstrong");

else:

    print("\nnot armstrong");

