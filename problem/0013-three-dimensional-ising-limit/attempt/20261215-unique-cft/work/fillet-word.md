# 净损失中两种脉冲排列的直接比较

[净损失第 2 节][net]只需要两份特定词等值。以下给出初等证明，代替[同端点词第 2–4 节][central]的分式群、中央扩张和自由群计算。仍须证明[局部替换 (2)][insert]和增长估计。这些是实质的场论和几何输入。

## 可用的局部差

取[扫盘 (1)][ridge]的乘法

$$
 g(a,b,c)g(a',b',c')=g(a+a',b+b',c+c'+2ba').
$$

两步 $x,y$ 的标架为 $g(h,d,hd)$ 与 $g(h,-d,-hd)$，$h,d>0$ 固定。以 $\sigma_j=\pm1$ 表第 $j$ 步的符号，长度 $n$ 的词的末标架为

$$
 \left(nh,\ d\sum_{j=1}^n\sigma_j,\ 
                hd\sum_{j=1}^n[1+2(n-j)]\sigma_j\right).           \tag{1}
$$

故 $x,y$ 各出现同样多次的回文词都给纯横移。下文称此种词为配平回文。用 $W^*$ 表倒序。

取 $J=\mathcal C-\mathcal I_{Z_\infty}$，只要求两条性质。

* **局部性**。若 $P,Q$ 末标架相同，且 $UPV,UQV$ 都给纯横移，则 $J(UPV)-J(UQV)$ 与 $U,V$ 无关。
* **增长**。下文两组比较所用的四条配平回文，在每字重复 $m$ 次后均有 $J=o(m^3)$。按[二次增长 (1)][growth]和[带帽费用 (1)][guarded]的候选证明可取 $O(m^2)$。步长、两肩静止长度和速度都固定。

第一条中任何一对 $P,Q$ 都有可用的补齐。取前缀 $U$ 令 $UP$ 两字等数，再取 $V=(UP)^*$。则 $UPV$ 为配平回文，$UQV$ 的末标架与之相同。不要求第二条路径也回文。记局部差为 $D(P,Q)$。同像三词用同一补齐，故 $D(P,Q)+D(Q,R)=D(P,R)$。在子词两端分别添加公共前后缀也不改变差。

## 三个相邻交换块

对任意词 $W$ 置

$$
                   L(W)=D(xy\,W\,yx,\ yx\,W\,xy).
$$

由 (1)，交换一对相邻异字对第三坐标的影响是与位置无关的 $\pm2hd$ 乘两字的符号差的绝对值，两次相反交换恰好相抵。故 $L$ 总有定义。更直接地，$xy$ 和 $yx$ 的标架都是纯横移加上常数第三坐标，彼此相差中央平移。

对任意 $U,V$，

$$
             L(U\,xy\,V)=L(U\,yx\,V)=L(U)+L(V).                   \tag{2}
$$

事实上，第一式两侧的比较可以在同一补齐内分两步进行

$$
 xy\,U\,xy\,V\,yx
     \ \longrightarrow\ xy\,U\,yx\,V\,xy
     \ \longrightarrow\ yx\,U\,xy\,V\,xy .
$$

先后差分别为 $L(V),L(U)$。第二种次序为

$$
 xy\,U\,yx\,V\,yx
     \ \longrightarrow\ yx\,U\,xy\,V\,yx
     \ \longrightarrow\ yx\,U\,yx\,V\,xy ,
$$

先后差分别为 $L(U),L(V)$。每一步都是两个不相交的相反交换，因而中间路径也有同一末标架。

由 (2)，$L$ 在任一相邻换位下不变，只依赖两个字数。特别 $L(U\,xy\,V)=L(UV\,xy)$，故

$$
              L(UV)-L(\varnothing)
       =[L(U)-L(\varnothing)]+[L(V)-L(\varnothing)] .
$$

取 $a=L(x)-L(\varnothing)$，$b=L(y)-L(\varnothing)$。由 $L(xy)=2L(\varnothing)$ 知 $L(\varnothing)=a+b$。从而

$$
             L(W)=a(\#_x W+1)+b(\#_y W+1).                       \tag{3}
$$

## 两次整块交换

令 $\mathcal J(H)=J(HH^*)$，要求 $H$ 中 $x,y$ 等数。对于 $H=U x^s y^t V$，将首半词的 $x^s y^t$ 变成 $y^t x^s$，在后半同时做镜像交换。每个 $x_i$ 和 $y_j$ 恰交叉一次，编号从左到右且同类字的次序不动。交叉时两者恰为相邻 $xy$。此时右边尚有 $s-i+\#_x V$ 个 $x$ 和 $t-j+\#_y V$ 个 $y$，这里计数只在首半词中。两个镜像交换对之间是这份右段与其倒序，(3) 给出的字数要乘二。因此

$$
 \begin{aligned}
 &\mathcal J(Ux^sy^t V)-\mathcal J(Uy^tx^s V)\\
 &\qquad=\sum_{i=1}^s\sum_{j=1}^t
   \left(a[2(s-i+\#_x V)+1]+b[2(t-j+\#_y V)+1]\right)\\
 &\qquad=st\left(a(s+2\#_x V)+b(t+2\#_y V)\right).                 \tag{4}
 \end{aligned}
$$

只用 $V=\varnothing$。取 $(U,s,t)=(\varnothing,m,m)$ 与 $(x^m,m,2m)$ 得

$$
 \begin{aligned}
 \mathcal J(x^m y^m)-\mathcal J(y^m x^m)&=m^3(a+b),\\
 \mathcal J(x^{2m} y^{2m})-\mathcal J(x^m y^{2m} x^m)&=2m^3(a+2b).
 \end{aligned}
$$

先固定每步几何，令 $m\to\infty$。增长条件给 $a+b=a+2b=0$，故 $a=b=0$。这里无需任何关于速度反号的场论对称性。

所有首半词的相邻换位现在都不改 $\mathcal J$。而 $x^M y^{2M}x^M$ 与 $(xyyx)^M$ 均为配平回文，各自首半词有 $M$ 个 $x$、$M$ 个 $y$。因此

$$
                  J(x^M y^{2M}x^M)=J((xyyx)^M).                   \tag{5}
$$

这已经给出[净损失 (4)][net]所需的等号，对任意 $M\ge1$ 成立。尚未由 (5) 证明压短边得到 $-i_X(2R)$ 的全额，也未证明局部性所用的子管对偶。

[net]: ../../20261214-fixed-point-subtraction/work/net.md
[central]: ../../20261214-fixed-point-subtraction/work/central.md
[insert]: ../../20261214-fixed-point-subtraction/work/insert.md
[growth]: ../../20261214-fixed-point-subtraction/work/growth.md
[guarded]: ../../20261214-fixed-point-subtraction/work/guarded.md
[ridge]: ../../20261214-fixed-point-subtraction/work/ridge.md
