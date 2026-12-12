# 两窗的有号计数积分与删图远对上盖

ising-c4-01 · Lacia。有限零场二体铁磁图上的推导，适用于任意自由删图。与[局部三阶递推](../walk/local.md)相比，只用两窗的零场协方差和各自首根，允许两份窗的方差任意大。输入为 [09 端的有限图角提升](../../20261211-ising-c4-09/coefficient/phase.md#条件角与单个实增量)、Lee–Yang、[正实部表示 (2)](../../20261211-conformal-locality/choice/magnetic/odd.md)和首根次可加性。实际切线上用[有号相位](../../20261211-scale-rigidity/zero/phase.md)、[远端严格性](../../20261211-scale-rigidity/zero/remote.md)及所引前提。

## 两窗

写 $M(w)=E e^{i\sigma(w)}$，$F(w)=\lambda_1(w)$ 是第一正根的倒数，$\lambda_n(w)$ 为按重数的第 $n$ 枚正根倒数。读数为零时各倒根取零。取任意 $f,g\ge0$，允许重叠。令 $V(f,g)=E[\sigma(f)\sigma(g)]$。则
$$
   \boxed{\quad
      [F(f+g)-F(f)]\,[F(f+g)-F(g)]\le V(f,g).
   \quad}                                                            \tag{1}
$$
特别地 $F(f+g)\le\max(F(f),F(g))+\sqrt{V(f,g)}$。更一般地，$L=\lambda_n(f+g)>F(f)$ 时，
$$
   \boxed{\quad
      \sum_{j=1}^n (L-\lambda_j(g))_+
                \le \frac{L\,V(f,g)}{L^2-F(f)^2}.
   \quad}                                                            \tag{2}
$$
所以任意排名均有 $\lambda_n(f+g)\le\max(F(f),\lambda_n(g))+\sqrt{V(f,g)}$。这些结论与窗所用的正磁单位相容。

先取有限连通铁磁图和非零正窗。记 $k$ 为实角表在非根处的提升计数，即固定任一站的条件角从零提升后，除以 $\pi$ 加 $1/2$ 取下整。它沿任何正方向非减。固定 $0<t<1/F(f)$，考虑
$$
      I_t(z)=-\log\frac{M(t f+z g)}{M(t f)M(z g)},\qquad I_t(0)=0 .
$$
在开上半平面内按 $s=0$ 至 $t$ 积分 $-\partial_s\log M(s f+z g)$，再加实数 $\log M(t f)$，得到上述分支。没有任何分母取近根的下界。Lee–Yang 给该路径无零，并且
$$
   \Im[-\partial_s\log M(s f+z g)]
            =-\Re\langle\sigma(f)\rangle_{i(s f+z g)}\ge0 .
$$
确实各复磁场实部均非正，单站实部的符号由 Lee–Yang 的仿射系数比较得到，场坐标为零时先严格逼近。故 $I_t$ 是 Pick 函数。它在原点全纯且实值。实轴上除两份离散根外，
$$
       \Im I_t(y+i0)=\pi[k(t f+y g)-k(y g)] .
$$
这可由[计数对数分支](../rank/real.md#有限图的计数积分)沿水平物理角路径提升得到。若在 $f,g$ 的正张成面边界读取对数，先给 $s$ 一个正的小虚部，取极限即可。有限连通图对 $\Im z>0$ 已由 $g\ne0$ 保证无零。

上半平面 Poisson 下盖在 $z=i\epsilon$ 处同除 $\epsilon$，送零，得
$$
   \int_{\mathbb R}
           \frac{k(t f+y g)-k(y g)}{y^2}\,dy
        \le I_t'(0)=
           \frac{E[\sigma(g)\sin(t\sigma(f))]}{M(t f)}
        \le\frac{t V(f,g)}{1-t^2 F(f)^2}.                            \tag{3}
$$
下盖也可由 Herglotz 表示丢掉非负的线性项及奇异部分得到。最后一式用正实部表示，$g$ 槽磁化沿 $f$ 的谱测度总量为 $V(f,g)$，支在 $[0,F(f)^2]$。此处只用了单腿实磁化，无须对混合高阶核统一求和。

若 $L=\lambda_n(f+g)>F(f)$，取 $t=1/L$。对 $y>t$，正窗单调性及 $M(t f+t g)$ 在第 $n$ 根处给 $k(t f+y g)\ge n$ 于非根处。于是 (3) 左侧至少为
$$
       \int_t^\infty \frac{(n-k(y g))_+}{y^2}\,dy
               =\sum_{j=1}^n (L-\lambda_j(g))_+ .
$$
这给 (2)。取 $n=1$，$A=F(f+g)$，得 $(A-F(g))(A^2-F(f)^2)\le A V(f,g)$。若 $A=F(f)$ 则 (1) 直接成立，否则除以 $A+F(f)$ 即证。任意有限图可先用趋零的正键连接各分量，再取极限，所有固定排名以实根性和整函数局部一致收敛传递。若有孤立删站，先去掉其权。无限格和实际切线对固定窗的 (1)–(2) 也由相同的连续性传递，后者不必在极限中另立 Pick 性。

## 有限多窗与八组小盒

取任意有限多份正窗 $f_j$，$S_j=\sum_{i\le j} f_i$，$m=\max_j F(f_j)$。由 (1) 与单调性，
$$
 \begin{aligned}
    (F(S_j)-m)_+^2-(F(S_{j-1})-m)_+^2
      &\le 2(F(S_j)-F(f_j))(F(S_j)-F(S_{j-1}))\\
      &\le 2 V(S_{j-1},f_j).
 \end{aligned}
$$
故不论份数多少，
$$
    \boxed{\quad
           F\Big(\sum_j f_j\Big)
                 \le m+\sqrt{2\sum_{i<j}V(f_i,f_j)} .
    \quad}                                                           \tag{4}
$$
在 $d$ 维格按边长 $r$ 的半开小盒分区，用每轴盒编号的奇偶性分为 $2^d$ 组。同组的不同盒两两距离至少 $r$。在任意有孔自由删图 $D$，设 $K_D(x,y)$ 为相应单位的二点，删去处计零。令
$$
       m_r=\sup_Q F_D(f\mathbf1_Q),\qquad
       W_r=\sum_{|x-y|_\infty\ge r} f_x f_y K_D(x,y).
$$
每组用 (4)，再按组作首根次可加以及 Cauchy–Schwarz，得
$$
       \boxed{\qquad F_D(f)\le 2^d m_r+2^{d/2}\sqrt{W_r} .\qquad}     \tag{5}
$$
$W_r$ 按有序对计。物理格距只改坐标，$r$ 可按格胞取整。$m_r$ 可以原全图的局部首根作上盖。取 $d=3$，若局部首根倒数一致趋零，只需在目标阈值下先选一个固定小 $r$，再要求远对总量充分小，即得[局部首根稿 (3)](../walk/local.md#站权与结论)。不需要先把小总质量部分切掉，也不要求局部方差有界。

## 后续根在小窗扰动下的总位移

仍取有限连通图。令 $b_j^+(t)$ 是 $M(t f+y g)$ 的第 $j$ 个正 $y$ 根的倒数，$b_j^-(t)$ 是负根按绝对值递增后的绝对倒数。$k(t f)=0$，沿 $g$ 穿越均取正向，故 $b_j^+(t)\ge\lambda_j(g)\ge b_j^-(t)$。把 (3) 两个半轴分别按每枚根移过的区间分层，得
$$
      \sum_j [b_j^+(t)-b_j^-(t)]
                           \le \frac{t V(f,g)}{1-t^2F(f)^2}.         \tag{6}
$$
可先将两个窗取处处严格正以保证穿越取向与单纯性，再对固定前缀取极限。各项非负，故上盖不依赖根数。对任一 $t$ 还可把 $f$ 沿正方向取到首根之前的任意角表，(3) 中的中项给实际的精细费用。没有结论说跨越 $f$ 自身第一枚根后同一无代价的位移上盖仍成立。
