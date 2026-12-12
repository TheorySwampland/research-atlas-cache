# 首能级在二与三之间的调和矩

ising-02，Lacia。采用[快速短距传递](transfer.md)的实际切线、磁质量和线段输入，将短距支的条件改为 t16w [首能级 (1)–(2)](../../20261211-conformal-locality/escape/level.md)、[点迹极限 (1)–(2)](../../20261211-conformal-locality/escape/limit.md)的快速反向支，且 $2<d<3$。另用其[磁矩一次项 (1)–(5)](../../20261211-conformal-locality/escape/variation.md)、[短距稿 (6)](../../20261211-conformal-locality/escape/length/short.md)、[自旋后裔 (5)](../../20261211-conformal-locality/escape/length/descendant.md)和[调和矩 (1)、(5)](../../20261211-conformal-locality/midpoint/harmonic.md)等候选输入。以下为条件推导。

## 结论

以 $\Delta$ 表短距端 $Q$ 的磁维数，$\delta=\Delta-1/2$，$a=3-d$，$h=a/2$，$\lambda=w(1-w)$。$Y$ 为首能级给出的标量初级态。按该态的协变式定义 $c_Y$，
$$
   \frac{\langle O_Y(z)Q(-e/2)Q(e/2)\rangle_Q}{K_Q(1)}
      =\frac{c_Y}{|z-e/2|^d|z+e/2|^d}\qquad(|e|=1).
$$
记
$$
      C_d=\frac{\pi^{3/2}\Gamma(d-3/2)\Gamma(h)^2}
                       {\Gamma(d/2)^2\Gamma(2h)},\qquad
      B_h(w)=\frac{\Gamma(2h)}{\Gamma(h)^2}\lambda^{h-1},
      \quad -G_h''=B_h,\qquad G_h(0)=G_h(1)=0 .
$$
则对任一整数 $j\ge1$ 有
$$
  \boxed{\begin{aligned}
       \lim_{r\downarrow0}\frac{I_{j,X}(r)}{r^{2j+a}K_X(r)}
          &=-c_Y C_d\frac{(h)_j^2}{(2h)_{2j}},\\
       \frac{P_X(r,w)}{r^a K_X(r)}
          &\longrightarrow -c_Y C_d\,G_h(w)
                         \qquad\text{对每个固定多项式测试}.
   \end{aligned}}                                                    \tag{1}
$$
并且
$$
       (2\Delta+r\partial_r)K_X(r)
                =(c_Y C_d+o(1))r^a K_X(r).                          \tag{2}
$$
若 $c_Y\ne0$，则[异质量传递 (1)](transfer.md#结论)的同样尺度与窗条件下，必有
$$
              |B(f,g)|>L^{d-5+2\delta-4\gamma} .                   \tag{3}
$$
当 $c_Y=0$ 时，(1) 只给相应小量。非零的 $Y$ 无须在两磁矩中可见，故未对整个 $2<d<3$ 分支断言 (3)。

## 积分

用 $O_e(r)=X(-re/2)X(re/2)/K_X(r)$。对 $n\perp e$ 的单位向量取 $p_\ell(x)=((e+i n)\cdot x)^\ell$，$\ell\ge0$ 为偶数。按自旋后裔稿中 $C_\ell(r)$ 的次序，先在每个半径作球面平均。则
$$
   \frac1{r^{\ell+a}}\int_{\mathbb R^3}
                    p_\ell(x)\langle\Theta(x)O_e(r)\rangle_X\,d^3x
       \longrightarrow c_Y C_d
               \int_0^1 (w-1/2)^\ell B_h(w)\,dw .                  \tag{4}
$$
固定 $L_0>4$，先在 $|x|\le L_0r$ 换元 $x=rz$。分离处的点迹极限由磁矩一次项稿末节的点窗逼近给出。在两磁点附近用短距稿 (6) 和 $w_X(t)=O(t^{3-d})$，此处 $w_X$ 指点迹的外投影预算。于是缩放后的上盖为距近磁点的 $-d$ 次幂，因 $d<3$ 可积。

核对 $L_0r<u=|x|<r_{0,\ell}$ 的尾项。$\ell\ge2$ 时用自旋后裔稿 (5)，连同点导数的壳代表上盖，归一磁对的 $\ell$ 阶部分在 $u/2$ 球外的条件二次范数至多 $C_\ell(r/u)^{\ell+1}$。该稿 (5) 本身只用短距端与高自旋排除，未用 $w_X(u)=O(u)$。$\ell=0$ 取居中并用 $C(r/u)^{2\alpha}$，$2\alpha>1$。迹的代表二次范数至多 $C u^{-d}$。故每个二幂带按左式归一后的费用至多
$$
        C_\ell \frac{u^{3+\ell-d}}{r^{\ell+a}}
                    (r/u)^{\ell+1}=C_\ell (r/u)^{d-2},
$$
总量在 $L_0\to\infty$ 时趋零。更大尺度先在固定球外条件化，取得 $O_\ell(r^{\ell+1})$，再用角动量稿的高于 $\ell$ 的指数或居中偶混合和点迹的大端 $O(u^{-3})$，带和归一后为 $O_\ell(r^{d-2})$。

余下为 $Q$ 上的两分母积分。先加 $e^{-\epsilon|z|^2}$，对两分母用指数参数 $tw,t(1-w)$，$t>0$，$0<w<1$。对 $z$ 作 Gaussian 积分，因调和性，$p_\ell$ 只取中心 $t(w-1/2)e/(t+\epsilon)$，故在 $t,w$ 上的可积上盖为
$$
         C_\ell t^{d-5/2}\lambda^{d/2-1} e^{-t\lambda}.
$$
送 $\epsilon\downarrow0$，积分 $t$ 给 $\Gamma(d-3/2)\lambda^{3/2-d}$。再乘 $\lambda^{d/2-1}$ 得 $\lambda^{h-1}$，前系数即 (4)。这份 Abel 极限与球截断一致，因为单位球面两分母乘积在大半径 $u$ 的 $\ell$ 阶投影为 $O_\ell(u^{-2d-\ell})$，按 $1/u$ 展开至 $\ell$ 阶即可。以上只在 $2<d<3$ 直接去尾。$d=2$ 时必须保留[全距离应力项](../../20261211-conformal-locality/escape/length/descendant.md#全距离应力项)。

按调和矩稿展开 $\lambda^j$ 即由 (4) 得 (1) 第一式。$-(\lambda^j)''$ 张成全部中点对称多项式，结合 $I_{j,X}(r)/r^{2j}=-\int P_X(r,w)(\lambda^j)''dw$ 即得第二式。用磁矩一次项稿的平移 Ward (3) 于两磁点，(4) 的 $\ell=0$ 项正给 (2)。

## 高质量窗

在[异质量传递 (3)–(9)](transfer.md#用线段消去低质量和对角)中，把归一分母换成 $r^a K_X(r)=r^{-\zeta+o(1)}$，其中 $\zeta=2\Delta-a=d-2+2\delta\in(0,3/2)$。相应的 $A$ 改读 $a_0=(3-\zeta)/2$。左端除去一次多项式后，(1) 的极限首幂为 $w^{1+h}$，系数非零。因
$$
                   a_0-(1+h)=-\delta<0 ,
$$
该稿 (5) 的连乘首项仍非零。(6) 的径向因子改为 $\prod_{i=0}^{j-1}(-\zeta/2-i)$，也不为零。逐窗上盖 (7)–(9) 不变，坏片仍有常数上盖。若无 (3)，其余片总量至多 $C R^{\zeta-2\gamma}$，与 $R^{\zeta+o(1)}$ 矛盾。

所用 Git blob 短号为首能级 735f5a0ab1b2、点迹极限 93317a00de86、磁矩一次项 d9ece76befef、短距稿 53c514141f0f、自旋后裔 ff877823bfc1、调和矩 729755263a51、异质量传递 fe37965fb031。
