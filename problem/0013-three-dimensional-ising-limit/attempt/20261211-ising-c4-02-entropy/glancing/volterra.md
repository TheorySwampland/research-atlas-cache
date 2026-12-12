# 双零自旋共同谱带的精确表示

Lacia，ising-max-02。题定三维临界最近邻自由态，增广网，先固定一条实际磁切线。采用[全角 Hankel (3)](../front/hankel.md)（Git blob 890e525ba2d8）、t16y [横向 Volterra 式 (5)][transverse]（7dda81c1234f）、[边缘上盖 (1)–(2)](edge.md)（201d38dfe37f）、[零静止角闭核 (1)](scalar.md)（07d1c567f61d）及各自候选前提。另用[菱形引理 (1)](diamond.md)（3da2109b0b73）。本文把 Hankel 核的能量移到 $E-M$，以始终有界的半平面乘子表述全部正纵动量条件。不对长度谱和质量谱交换次序。

## 两个低空间

取 $S=0$ 的奇内部空间 $\mathcal K_0$，取静止自旋和实验室角均为零的物理空间。以后者的归一化角向量 $(2\pi)^{-1/2}$ 为单位省略角变量。$M$ 是质量，$E$ 是能量。按质量的谱表示，物理空间为 $L^2(dp;\mathcal K_0)$，$p=E-M>0$。记内部长度带为
$$
    L_r^0=\mathcal K_0\cap\{\Lambda\le r\},\qquad
              N_r^0=L_r^0\ominus\mathbb C z_{r,0}.
$$
后者扣去 06 的低质量首项代表。在直积分中也可改用[零行稿 (1)](scalar.md#测什么)或[全族稿 (5)](family.md#一枚固定磁波)的积分后代表，一次选一种。令 $D_r=L_r^0$ 或 $N_r^0$，均为右连续递增谱族，闭并为全空间。确实第一种由 t16w [闭包 (1)][match]，第二种还用 $\|z_{r,0}\|\to\infty$ 与嵌套相容性，在任一固定小带的向量上，投向单位化 $z_{r,0}$ 的范数趋零。余弦传播在两者上都有速度上盖一，第二种用低质量首项在 $\cos(t M)$ 下不变。写 $A$ 为相应自伴长度，$\mathbf1_{A\le r}$ 的像是 $D_r$。

令 $\mathcal C_R(D)$ 为上述两角为零的物理波中满足
$$
       \widehat v(b,Y)\in D_{\sqrt{(R-bY^2)/b}}\quad (bY^2<R),
            \qquad \widehat v(b,Y)=0\quad (bY^2>R)                   \tag{1}
$$
的闭空间，帽号表示在第一光轴 $b=(E-p_1)/2,\ k=p_2$ 的 $k$ 上作酉 Fourier 变换。对 $L^0$ 即是真实 $P\le R$ 与两角零的交 $\mathcal A_R$，因静止零行没有标架相位，且普通角零使一条轴足够。对 $N^0$ 即是 $\mathcal Z_R^0$。确实在给定 $b$ 上，闭核条件先对 $z_{\sqrt{R/b},0}$ 读，横 Fourier 后它不变，在更小的允许长度可将代表截短。故以下同时计算两份投影。测度版本只要求同一内部空间上的 $M,D_r$。

## 有限门槛

用酉变换及平移反射
$$
     \mathcal A u(x)=\int_0^\infty J_0(2\sqrt{xp})u(p)\,dp,\qquad
        (\mathcal T_R u)(y)=\mathbf1_{y<R}\mathcal A u(R-y).
$$
$\mathcal T_R$ 是到 $L^2(\mathbb R;\mathcal K_0)$ 中 $y<R$ 部分的满等距。以下 $\mathcal F$ 从 $y$ 到 $\xi$ 的核为 $(2\pi)^{-1/2}e^{-i\xi y}$。定义
$$
      Z_b g=\mathcal F^{-1}
          \exp\!\left(\frac{i(M-2b)^2}{4b\xi}\right)\mathcal F g .
$$
它是酉，保留每个 $[a,\infty)$ 支撑，因乘子在下半面解析收缩。则
$$
 \boxed{\begin{aligned}
    \mathcal T_R\,\mathcal C_R(D)=
       \big\{g:\ \operatorname{supp}g\subset[0,R],\quad
          (Z_b g)(y)\in D_{\sqrt{y/b}}\quad
            \text{于几乎处处 }0<y<R,\ \forall b>0\big\}.
 \end{aligned}}                                                     \tag{2}
$$
在 $y>R$ 不加条件。

首先全角 Hankel 支撑给 $\mathcal A u$ 支在 $0\le x\le R$。反向考虑满足该支撑的普通波。固定 $b$，令 $s=bY^2$。由于
$$
            p=\frac{k^2}{4b}+\frac{(M-2b)^2}{4b},
$$
横向 Volterra 稿 (5) 的核计算给 $s>R$ 时输出零，$0<s<R$ 时给
$$
   (2b)^{-1/2}\widehat v(b,\sqrt{s/b})
           =\left[I^{1/2} Z_b g\right](R-s),\qquad
   I^{1/2}w(y)=\frac1{\sqrt\pi}\int_0^y\frac{w(u)}{\sqrt{y-u}}\,du .
                                                                    \tag{3}
$$
左侧省略同一归一化角因子。可先截有界质量，右边的 $Z_b$ 在正半轴的 Laplace 乘子是 $e^{-(M-2b)^2/(4bz)}$，$\Re z>0$。与 $z^{-1/2}$ 相乘后逆变换核为 $(\pi y)^{-1/2}\cos((M-2b)\sqrt{y/b})$，由 Gaussian 积分得到，即为横 Fourier 的圆周积分。撤质量截断时，右边在任一有限区间二次范数下由 $Z_b$ 的收缩及半阶核的一次范数控制。左边由外变量等距，先在正紧 $b$ 段上取通常的二次极限，注意 $ds=2bY\,dY$ 在所用 $Y$ 有界。截断只为计算 (3)，不要求截后保 (1)。

若 $w(y)\in D_{\sqrt{y/b}}$，则其半阶原函数也在同一移动带，因带递增。反之再作半阶积分，得到普通原函数，左差商及 Lebesgue 微分即恢复 $w$ 的带条件。又 $v$ 对 $k$ 偶，故 (3) 足够。最初的几乎处处 $b$ 可换成全部 $b$，因 $b\mapsto Z_b$ 强连续，固定 $b$ 可取从更大良好值递降的序列，此时所需带只收紧。证 (2)。

## 无穷门槛

在同一 $L^2(dy;\mathcal K_0)$ 上定义
$$
   \mathcal W f=\mathcal F^{-1}(e^{iM/\xi}f(\xi)),\qquad
   \mathcal B(D)=\{f:\ f(\xi)\in D_{1/|\xi|}\text{ 几乎处处},\
                                  e^{iM/\xi}f(\xi)\in H_-^2\}.
$$
记 $P_R(D)$ 为 $\mathcal C_R(D)$ 的正交投影，$P_{\mathcal B(D)}$ 也取真正的交投影。则
$$
    \boxed{\qquad
           \mathcal T_R P_R(D)\mathcal T_R^*
               \longrightarrow
                     \mathcal W P_{\mathcal B(D)}\mathcal W^*
                                  \quad\text{强}.
           \qquad}                                                 \tag{4}
$$
事实上 (2) 右边去掉上端，即要求 $g$ 支于 $y\ge0$ 且所有 $b$ 的条件对整条正半轴成立，所得空间由[菱形引理 (1)](diamond.md#等价)恰为 $\mathcal W\mathcal B(D)$。其中每个 $g$ 截到 $[0,R]$ 后均在 (2) 中，由 $Z_b$ 的支撑性。反向若 (2) 中的有界列在 $R\to\infty$ 时弱收敛，则极限支于正半轴，并满足每个固定 $b$ 的每个有限区间条件，因为这些条件均为闭子空间条件。于是极限属于同一空间。对任意固定输入取投影，用两方向分别判别投影极限的正交性和所属空间，最后用范数平方等于和输入的配对得强收敛。

## 边缘调制

对[边缘稿 (1)](edge.md#有号包络)的零普通角和零静止自旋波 $\mathcal G_R f$ 有
$$
       \mathcal T_R\mathcal G_R f
                   \longrightarrow e^{i\pi/4}\mathcal W f
                                                   \quad\text{强}.
                                                                    \tag{5}
$$
先取输入支在 $0<c<|\xi|<C$，质量截紧，光滑于 $\xi$。在 $y$ 的固定紧段，以 $E=R r^2,\ r>0$ 代入 Hankel 积分。令 $x=R-y$，则
$$
   2\sqrt{xp}=2\sqrt{(R-y)(Rr^2-M)}
                         =2Rr-y r-M/r+O(R^{-1}) .
$$
使用 $J_0(2u)=(e^{i(2u-\pi/4)}+e^{-i(2u-\pi/4)})/(2\sqrt{\pi u})+O(u^{-3/2})$。由 $dp=2Rr\,dr$ 和输入的 $R^{-1/2}(2r)^{-1/2}$，非振荡项恰为
$$
       \frac{e^{i\pi/4}}{\sqrt{2\pi}}
          \int_{\mathbb R} e^{iy\xi+iM/\xi}f(\xi)\,d\xi .
$$
负岸用输入相位 $i$，有 $i e^{-i\pi/4}=e^{i\pi/4}$。余下两项在 $r$ 严格非驻相，积分趋零。所得局部强收敛给整体弱收敛，范数由 $\mathcal G_R$ 渐近等距及 $\mathcal W$ 酉而收敛。一般输入按共同有界性与稠密性。

合并 (4)–(5) 即
$$
 \boxed{\qquad
   \|P_R(D)\mathcal G_R f-\mathcal G_R P_{\mathcal B(D)}f\|
                                    \longrightarrow0 .
      \qquad}                                                       \tag{6}
$$
所以在两角零交中，原边缘稿的两个必要条件联合起来也充分，且给出正交投影极限。这里没有宣称去掉自旋交后仍为同一充分条件。

[transverse]: ../../20261211-scale-rigidity/sphere/transverse.md#横坐标-fourier-和-volterra-逆
[match]: ../../20261211-conformal-locality/horizon/match.md#闭包与记号
