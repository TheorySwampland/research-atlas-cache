# 位置概率在自身采样点的临界局部振荡

本端 ising-03，Lacia。采用[临界法向图尾 (1)、(7)](normal.md)及其全部候选前提，特别是 $K_*^2=k^2+M^2=2ab$ 的二重对易子等号。下面的测试不同于[短集合稿](small.md)中对每一枚 Fourier 读数单独截断。这里先截断位置概率的实空间振荡，再作 Fourier 积分。选定卷积核后，交叉二重对易子逐点非负。

## 逐条切线的结论

令 $\nu$ 为内部位置概率 $\mu$ 在共同谱上的标量实现。对 $r>0$、$x\in\mathbb R$ 定义
$$
 \begin{aligned}
  \mathcal F&=\left\{\varphi\in C_c^\infty((-1,1);\mathbb R):
       \|\varphi\|_\infty+\|\varphi'\|_\infty\le1,\quad
                 \int\varphi=\int u\varphi(u)\,du=0\right\},\\
  d_r(\nu,x)&=r^{-3/2}
       \sup_{\varphi\in\mathcal F}
             \left|\int\varphi\!\left(\frac{y-x}{r}\right)d\nu(y)\right|.
 \end{aligned}
$$
该上确界可取可数稠密族。它给出尺度 $r$ 窗内以仿射密度作近似时的误差下界，因为每个测试都消去仿射项。对每枚实际切线，在内部共同谱几乎处处，再对 $\nu$ 几乎每个 $x$，有
$$
 \boxed{\begin{aligned}
     &\limsup_{r\downarrow0} d_r(\nu,x)>0,\\
     &\text{对每个 }\epsilon>0,\quad
       d_{2^{-j}}(\nu,x)\ge\exp[-(\log j)^{1+\epsilon}]
                                     \quad(j\text{ 充分大}).
 \end{aligned}}                                                      \tag{1}
$$
第一式允许上极限无穷。故在任何正质量开区间里，位置概率都不能由局部有界变差的密度给出。更一般地，几乎每个自身采样点都不许存在随 $r$ 改变的 $a_r,b_r$ 使
$$
       \|\nu-(a_r+b_r(y-x))\,dy\|_{\rm TV,(x-r,x+r)}
                                             =o(r^{3/2}).
$$
总变差条件蕴含 $d_r\to0$。若某处开区间上密度为局部 BV 函数，则 Lebesgue 几乎处处有有限导数的代表，在这些点取常数密度即可有 $O(r^2)$ 的总变差误差。也可直接用 $2r$ 乘该窗内的变差测度，后者在 Lebesgue 几乎处处为 $O(r)$。因此该区间不能有正质量。这里没有要求区间外也有密度。若同一区间另有一份奇异成分，仅对绝对连续部分设 BV 并不保证上述误差。

## 一枚有号卷积核

取两个非负非零的实光滑窗 $h_1,h_2$ 分别支在 $(1,2),(4,5)$。在正半轴定义
$$
    \psi'(u)=-h_1(u)+c h_2(u),\qquad
          c=\frac{\int u h_1(u)\,du}{\int u h_2(u)\,du}.
$$
从无穷远以零为边值积分定 $\psi$，再作偶延拓。则 $\psi\in C_c^\infty(-5,5)$ 且 $\int\psi=\int u\psi(u)\,du=0$。对于 $1\le\theta\le11/10$，
$$
 \begin{gathered}
     b_0(\theta)=\int e^{i\theta u}\psi(u)\,du>0,\\
     k_\theta(u)=-\frac{\psi'(u)\sin(\theta u)}
                         {\theta b_0(\theta)}\ge0,\qquad
                             \int k_\theta=1 .
 \end{gathered}                                                       \tag{2}
$$
因为两段上正弦分别为正、负，且分部积分给归一化。$b_0$ 在此紧区间有共同正下界。

以下先在单位中心窗的 $b$ 正紧带上。用 $\rho$ 记完整位置概率，亦即 $\nu$ 经 $x\mapsto Y+x$ 的平移，$Y=i\partial_k$。写 $G_g=\rho(g)$。取 $0<t\le1/2$，$0<q<1/4$，$1\le pt\le11/10$。令 $\chi\ge0$ 实光滑紧支，在所测固定紧区间 $I$ 的五邻域上为一。$f$ 为在 $\chi$ 支撑的五邻域为一的实光滑紧窗。置
$$
       D_t(y)=t^{-1}\int \psi((y-x)/t)\,d\rho(x),\qquad
        T(s)=q\sqrt t\,\Phi\!\left(s/(q\sqrt t)\right),
$$
其中 $\Phi$ 是光滑实函数，$\Phi(0)=0$，$0\le\Phi'\le1$，在 $[-1,1]$ 上 $\Phi'=1$，支在 $[-2,2]$ 的是 $\Phi'$。特别 $|T|\le2q\sqrt t$。定义复乘子
$$
    A_p=\rho(f(x)e^{ipx}),\qquad
      B_p=b_0(pt)^{-1}\!\int e^{ipy}\chi(y)T(D_t(y))\,dy .
$$
用下标 $j=1,2$ 分别表示实部、虚部。

## 非负的交叉项

令 $\Gamma(F,G)=[F,[K_*^2,G]]/2$。对实光滑有界剖面有 $\Gamma(G_g,G_h)=\rho(g'h')$，由内部速度等号加上 $Y$ 的动能。对有限个读数的光滑函数作链式法则，若其变分分别为 $V_F,V_G$，则 $\Gamma(F,G)=\rho(V_F' V_G')$。这里撇号对位置求导，不改变所用概率。对 $B_p$ 中的积分可先作 Riemann 和。这时变分公式为
$$
             V_{B_p}'(x)=
                -\frac1{t^2 b_0(pt)}
                    \int e^{ipy}\chi(y)T'(D_t(y))
                                      \psi'((y-x)/t)\,dy
$$
的相应有限和。固定 $p,t,q$ 时被积函数及变分的一次位置导数在所有概率上一致连续于 $y$，因为 $\psi$ 和 $T$ 的各导数此时有界。各项在一阶图的极限也存在，理由是对乘子差 $V$，有
$$
    \|K_* Vz\|^2=\langle z,\Gamma(V,V)z\rangle+
                   \Re\langle K_*^2 z,V^2z\rangle
$$
先用于实部与虚部和 $z\in\operatorname{Dom}K_*^2$。有限光滑演算可按[短集合稿](small.md#短集合)的 Fourier 论证。全程只在这些测试上使用图极限。

有 $\|V_{B_p}'\|_\infty\le C/t$。取与 $A_p$ 两个同名实分量的交叉项之和。$V_{B_p}'$ 的支撑内 $f=1$，故 $V_{A_p}'(x)=ip e^{ipx}$，于是
$$
 \boxed{\quad
  p^{-2}\sum_{j=1}^2\Gamma(A_{p,j},B_{p,j})
      =\int d\rho(x)\int \chi(x+tu) k_{pt}(u)
                                      T'(D_t(x+tu))\,du .
       \quad}                                                       \tag{3}
$$
确切地说，两实部相乘加两虚部相乘就是 $\Re(\overline{V_{A_p}'}V_{B_p}')$，取实部后出现 $-\sin(ptu)$。这是 (2) 所需的符号。右侧非负，且在 $x\in I$ 并满足对全部 $|u|\le5$ 有 $|D_t(x+tu)|\le q\sqrt t$ 时，内积分等于一。

对于 $|u|\le5$，函数 $s\mapsto\psi(u-12s)$ 的支撑紧含于 $(-1,1)$，零阶、一次矩消失，光滑一阶范数一致。因此
$$
           |D_t(x+tu)|\le C_\psi\sqrt t\, d_{12t}(\rho,x).
$$
于是 (3) 的右侧逐点至少是 $\rho\{x\in I:d_{12t}(\rho,x)\le c_\psi q\}$，其中 $c_\psi>0$ 固定。

## 图截断与频率平均

固定 $\sigma>1$ 和[临界法向尾 (7)](normal.md#gevrey-版本)的稠密测试 $z$。记 $\operatorname{av}_p$ 为 $[1/t,11/(10t)]$ 的归一 Lebesgue 平均。由 Plancherel，
$$
        \operatorname{av}_p\|B_p z\|^2\le C q^2 t^2\|z\|^2 .
                                                                    \tag{4}
$$
确实 $T(D_t(\,\cdot\,))$ 在频率积分中保持不变，乘 $\chi$ 后平方积分至多 $C q^2t$。平均再付 $10t$。对实部和虚部逐项仍成立。

取 (3) 于 $z$ 的期望。每个交叉项用质量型极化写成
$$
   \Re\langle K_* A_{p,j}z,K_* B_{p,j}z\rangle
                -\Re\langle K_*^2z,A_{p,j} B_{p,j}z\rangle .
$$
第二项除以 $p^2$ 后为 $O_z(q)$。两个一阶图向量的范数均至多 $C_z p$，由变分导数上盖即可。对第一项在 $K_*=Rp^2$ 分开，$R\ge2$。低带由 (4) 在除以 $p^2$ 后的平均绝对值至多 $C_z Rq$。高带在 $A_{p,j}$ 一端用法向尾 (7)，得到
$$
   \left\langle z,\ \rho\{x\in I:d_{12t}(\rho,x)\le c_\psi q\}\ z\right\rangle
       \le C_z\big(Rq+e^{-c_z(\log R)^{1/\sigma}}\big).
$$
取 $R=q^{-1/2}$，调整常数得
$$
 \boxed{\quad
   \sup_{0<r\le1}
      \left\langle z,\ \rho\{x\in I:d_r(\rho,x)\le q\}\ z\right\rangle
          \le C_{z,I} \exp(-c_{z,I}|\log q|^{1/\sigma})
             \qquad(0<q<1/4).
        \quad}                                                      \tag{5}
$$
乘子由一控制，故对任一固定 Hilbert 向量，左侧仍在 $q\downarrow0$ 时趋零。这里没有主张常数对单位球一致。

## 零集与缩放

固定紧区间 $I$。若 $d_{2^{-j}}\to0$，则对每个 $q>0$，(5) 左侧的事件对充分大的 $j$ 成立。按 Fatou 后送 $q\to0$，得到此事件在完整位置概率下质量为零。对 (1) 第二式取 $1<\sigma<1+\epsilon$，令 $q=\exp[-(\log j)^{1+\epsilon}]$。由 (5) 可求和，故对应坏事件仅有有限多次。对稠密族向量成立的正乘子零集结论自动传到共同谱。可数紧区间穷尽及取可数 $\epsilon$ 即可。

现在平移 $Y$ 对 $d_r$ 与自身采样的结论没有影响，故可去掉 $Y$。单位中心窗上的结论先对几乎处处 $X_t$ 的内部位置概率成立。按 02 [有限窗换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)，其位置相对原切线只作固定正倍率缩放。若位置乘 $c>0$，则 $d_{cr}$ 为原 $d_r$ 乘 $c^{-3/2}$。为了比较相邻的尺度，须计算小窗测试缩入稍大窗后的导数代价，有
$$
         d_{r'}\le (r/r')^{5/2}d_r\qquad(0<r'\le r).
$$
这是将小窗测试在大窗无量纲坐标中乘 $r'/r$ 即得，两个零矩都保持。因而对所有小正 $r$，可在 $[r/2,r]$ 内取一个二幂点传递第二式，固定因子由略减 $\epsilon$ 吸收。第一式对所有尺度的上极限对缩放亦不变。这就把 (1) 还原到指定的每一枚实际切线。

**尚缺**　(1) 对离散概率可自动满足，亦不排除密度在典型点处达到或低于 $1/2$ 次的振荡。没有由此排除一般的连续位置成分或证明 C。
