# 任意固定道数的随机门槛

ising-04，Lacia。承接[正剂量计价 (1)–(4)](weight.md)与[格面配对 (3)–(4)](speed.md)，采用其上游。目标是把 01 [随机前缀 (3)][band] 的两个抵消量都保留到**实际抵消后的阶数**。以下给出所有固定道数。仍只移动空带。

## 结论

在题定三维临界零场原格，取非零非负有限表 $h,k$ 支于 $B_r(0)$，沿第一轴平移 $k$ 至 $k_L$。记 $a=\sum_i h_i,\ b=\sum_i k_i$。对正剂量平方参数 $s$ 取
$$
  J_s(L)=\Lambda(\sqrt s(h+k_L))-\Lambda(\sqrt s h)-\Lambda(\sqrt s k),
       \qquad l(s)=Q(\sqrt s h)/\sqrt s,\quad m(s)=Q(\sqrt s k)/\sqrt s .
$$
$\Lambda$ 为零场对数矩母函数，$Q$ 为远荷。令 $R_n F=F(0)-\sum_{j<n}(-1)^j F^{(j)}(1)/j!$，定义
$$
        C_n(L)=R_n[J_s(L)/s],\qquad U_n=R_n(lm).
$$
则对每个固定整数 $n\ge1$、每个固定整数 $d\ge0$，有
$$
 \boxed{\quad
    L^d|\Delta^d(C_n(L)-q_L U_n)|
             \le C_{n,d}(r/L)^\gamma q_L U_n,\qquad U_n>0 .
 \quad}                                                              \tag{1}
$$
$\Delta$ 为原格一步前差，$q_L=G(0,Le_1)$，$\gamma>0$ 可取与 $n,d$ 无关。常数和足够的分离倍率可以依赖 $n,d$，与两表的形状、浓度、强度、相对单位均无关。故在此范围 $(-1)^d\Delta^d C_n>0$。在一般 $s_0>0$ 处只须将两表同乘 $\sqrt{s_0}$，再除 $s_0$。在任一实际切线上，用光滑非负紧支体窗，改为轴二点 $K_X(L)$ 和普通导数，结论相同。

例如 $C_2=E[\sigma(h)\sigma(k_L)]-2J_1+\partial_s J_s|_1$。在切线上取每一窗 $f$ 的 Lee–Yang 正根倒数平方 $x_j(f)$。设 $T_1,\ldots,T_n$ 独立同分布，分布函数为 $x/(1+x)$，$x\ge0$。则 $C_n$ 正是下列读数在双胞上的值减去两份单胞值，
$$
          E_T\sum_j (x_j(f)-\max_{i\le n}T_i)_+ .
$$
由 01 [实轴乘积][band]，$\Lambda(\sqrt s f)/s=\sum_j\int_0^{x_j}(1+s y)^{-1}dy$。对被积项施 $R_n$ 得 $(y/(1+y))^n$，即最大门槛的分布函数。求和交换用 $\sum x_j<\infty$。不作逐根的单调性推断。

## 一份上盖同时控制两胞

仍用[正剂量计价](weight.md)的下标 $F_j=(-1)^j F^{(j)}(1)/j!$，令
$$
   \chi=\left(\frac{D_n(h)}{a}+\frac{D_n(k)}{b}\right)^{1/n},
            \qquad D_n(h)=R_n l,\quad D_n(k)=R_n m .
$$
因 $l_j,m_j\ge0$ 且各自全和为 $a,b$，两列除以各自总质量后是概率，$U_n/(ab)$ 是两个独立计数之和至少为 $n$ 的概率。因此
$$
 \begin{aligned}
      &0<ab\chi^n/2\le U_n\le ab,\qquad
          \chi\le2^{1/n},\\
      &P_\alpha(h)\le C_n a\chi^\alpha,\qquad
           P_\alpha(k)\le C_n b\chi^\alpha
                          \quad(0\le\alpha\le n).
 \end{aligned}                                                       \tag{2}
$$
第二行由[计价 (1)](weight.md)及 Hölder 得到。当 $\chi$ 充分小时，
$$
                      q_r ab\le C_n\chi .                            \tag{3}
$$
确实 $a-Q(h)=D_1(h)\le P_1(h)\le C_n a\chi$，于是 $Q(h)\ge a/2$。由[奇投影 (1)](odd.md) 得 $q_r a^2\le C_n\chi$，对 $b$ 同样。

## 奇部

在两侧内壳上用[计价 (2)](weight.md)的 $f,e$ 及第二侧对应的 $\tilde f,\tilde e$。记 $[F,H]_L=E[F\,\tau_L H]$，$\tau_L$ 为移位。内壳互不接触，故
$$
     A(s,L):=\frac{e^{J_s(L)}-1}{s}
           =[f(s),\tilde f(s)]_L+s[e(s),\tilde e(s)]_L .             \tag{4}
$$
奇部的 $R_n$ 等于
$$
         [R_n f,\tilde f(0)]_L+\sum_{j<n}[f_j,R_{n-j}\tilde f]_L .
$$
按[格面配对 (4)](speed.md)，各项首项相加给 $q_L U_n$。误差和及 $L^d$ 乘其 $d$ 阶格差至多
$$
 C_{n,d}(r/L)^\gamma q_L
          \left(P_n(h)b+\sum_{j<n} P_j(h)P_{n-j}(k)\right)
       \le C'_{n,d}(r/L)^\gamma q_L ab\chi^n .
$$

## 偶部与对数

令 $\tau=g_L/g_r$。偶部配对的两端均是零均值，传到距离 $L/3$ 的格面时，每端除了上盖还付 $C\tau^2$，见[偶融合][fusion]。$R_n(sF)=-F_{n-1}$，所以 (4) 中偶部的贡献及 $L^d$ 乘相应差分至多
$$
       C_{n,d}\tau^4 q_r
           \sum_{j=0}^{n-1}P_{j+1/2}(h)P_{n-j-1/2}(k)
                 \le C'_{n,d}\tau^2 q_L ab\chi^n .
$$
这一处若只用任意实强度的零次振幅上盖，会损失低阶消去。

还须把 $A$ 换成 $J_s/s$。当 $\chi$ 小于 (3) 的阈值时，先在 $0\le j\le n-1$ 取
$$
       L^d|\Delta^d A_j|\le C_{n,d} q_L ab\chi^j .                  \tag{5}
$$
由 (4)，奇部两端的阶数和为 $j$。偶部先去掉 $s$，两端指数和为 $j+1$ 或 $j$，用 (2) 即得。下文要使用的各阶 $d'\le d$ 同时成立。取
$$
       J_s/s-A=\sum_{l\ge2}(-1)^{l+1}s^{l-1}A^l/l .
$$
可在一附近的固定小复盘展开，因[计价 (3)](weight.md)和两端格面上盖使 $|sA|\le C\tau^2$。每一项在零点的值为零。对 $R_n(s^{l-1}A^l)$，所取 $A^l$ 的系数阶数 $j$ 必须满足
$$
                \max(0,n+1-l)\le j\le n-1 .
$$
事实上以 $w=1-s$ 展开，若 $j+l-1<n$，整个 $w^j(1-w)^{l-1}$ 的系数都被求和，和为零。按格差乘积公式及 (5)，此项乘 $L^d$ 后的绝对值至多
$$
        C_{n,d}^{\,l}(1+l)^{C_{n,d}}
                     (q_L ab)^l \chi^{\max(0,n+1-l)} .
$$
差分中各 $L$ 的偏移在 $0,\ldots,d$ 内，对上盖无影响。用 (3) 得 $q_L ab\le C_n\tau^2\chi$，故取 $L/r$ 充分大后全和至多 $C_{n,d}\tau^2 q_L ab\chi^n$。

若 $\chi$ 有前述固定正下盖，在 $|s-1|\le c$ 直接用[计价 (3)](weight.md)与格面上盖得
$$
       L^{d'}|\Delta^{d'}A(s,L)|\le C_{d'} q_L Q(h)Q(k)
                               \le C'_{d'}\tau^2
                  \qquad(0\le d'\le d).
$$
故对数级数在此盘的代价至多 $C_d \tau^2 q_L ab$，Cauchy 给 $R_n$ 代价至多 $C_{n,d}\tau^2 q_L ab\chi^n$。以上两段都只在零点恢复函数值，没有要求从一处展开的对数级数在全闭盘收敛。

合并 (2) 并用滑动幂即得 (1)。向切线传递同[单门槛稿末节](speed.md#实际切线与随机门槛)，固定正剂量处的剂量导数用局部整函数收敛、正实分母非零及远荷收敛。$U_n>0$ 在极限也成立，由 $D_1(h)\gtrsim q_r a Q(h)^2$ 和 (1) 所用的 $D_n(h)\gtrsim_n a(D_1(h)/a)^n$，若极限荷为零则直接用 $D_1(h)=a$。本稿没有令 $n$ 随分离倍率趋无穷。

[band]: ../../20261211-c4-01-dilation-order/rank/band.md#随机前缀
[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
