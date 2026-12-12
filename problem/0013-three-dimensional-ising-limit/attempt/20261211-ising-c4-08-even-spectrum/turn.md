# 四参数的两组检验都看不见对称余项

本端 ising-c4-08。用[三参数分解 (1)、(5)](permutation.md)、[质量极化 (1)–(3)](four.md)及 07 的[带号自旋和无权配对 (1)–(5)](../20261211-ising-c4-07-radial-comparison/commutator/four.md)。本页只检验两组消去双读数后的**线性方程**，并非构造它们的物理实现。

写 $p+r=q+s=v$，$t=p-q=s-r$，$x=(p,q;r,s)$，$Tx=(p,q;-s,-r)$，$Ux=(r,s;p,q)$，$Vx=(q,p;s,r)$。将已知的一次核 $K(p,q,h)$ 改成
$$
            K(p,q,h)+h^2(p-q-h)^2 F(p,-q,h)
$$
其中 $F$ 是完全对称、同时变号不变的实函数，在开象限内光滑。于是只要原方程成立，改动后也成立。以下避开所有零分母，涉及连续端点另取极限。令
$$
    A=F(p,-q,-r),\quad B=F(p,-q,s),\quad
    C=F(r,-s,-p),\quad D=F(r,-s,q).
$$
$T$ 只互换 $A,B$，$U$ 互换 $(A,B)$ 和 $(C,D)$。以下 $\Delta$ 表各项的变化。

## 质量型

[质量极化 (3)](four.md) 的左端变化为
$$
                  2rs(A+B)-2pq(C+D).
$$
右端第一份校正的变化为
$$
    \Delta C(p,q;r,s)
       = s(v+q)A+r(v+p)B-q(v+s)C-p(v+r)D .
$$
这里 $C$ 不带参数表示上面的函数值。具体在读 $K(p,-s,-r)$ 时，新项为 $r^2(v+s)^2 C$，在读 $K(-p,s,q)$ 时，新项为 $q^2(v+p)^2 B$，两份匹配传递的改动均为零。加上 $Tx$ 的校正便得左端。

## 无权及带号自旋

用 07 所引稿的 $c_x,j_x,d_x^0$ 记号。匹配传递的两个偏导数也均无变化。于是
$$
 \begin{split}
        \Delta c_x &= A+B-C-D,\qquad
              \Delta d_x^0=-t(A+B),\\
        \Delta j_x&=2q A-2p B+2s C-2r D .
 \end{split}
$$
例如直接用 $W(s,q)=-iJ\mathcal E(s,q)$，其正行乘子是 $\mathcal E(s,q)$ 的正行乘 $-2z$，$z=iM$。分母分解后，$v_{-s},v_q$ 两项的系数为 $-2s/(v+s)^2,-2q/s^2$，余项只涉及 $v_v,v'_v$，且三个 $v$ 项系数之和为零。于是 $\langle X(r,p),W(s,q)\rangle$ 的变化为 $2sC+2qA$，减去另一份配对即得所列 $\Delta j_x$。这也可由 07 的 (1) 直接代入计算。

由表可见 $\Delta c_x=\Delta c_{Tx}=\Delta c_{Vx}$，并且
$$
     \Delta(d_x^0+d_{Ux}^0-t c_x)
       =-2t(A+B-C-D)=\Delta(j_x+j_{Tx}) .
$$
所以两组约束都容许任意这种改动。保留 $\langle X(r,p),X(s,q)\rangle$ 及其质量或自旋分布的检验不在此列。

**核验。** 本页消项为符号运算。另用 [turn.py](turn.py) 验算[角矩阵例](pair.md)的完整带号标量式，在与 [four.py](four.py) 相同的整数盒内，额外排除部分分式退化点，余下 610 组均通过有理数测试。采用的是匹配传递导数位于正负实半轴的公式，$t=0$ 取零。
