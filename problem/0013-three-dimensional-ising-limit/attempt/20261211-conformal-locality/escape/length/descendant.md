# 全部调和矩的短距系数

采用[高自旋排除 (1)](../current.md)、[短距首项](short.md)、[任意角动量 (1)](../../../20261211-scale-rigidity/mirror/boost.md)及[调和矩 (1)](../../midpoint/harmonic.md)等候选输入。固定 $X$ 的短距极限 $Q$ 有尺度律，$X$ 不预设尺度律。记 $\Delta,C_T$ 为 $Q$ 的系数，$\mathcal B_X,w,c_Y$ 如[短距稿](short.md)。记 $B_h(v)\,dv$ 为 $\mathrm{Beta}(h,h)$ 概率，$\lambda(v)=v(1-v)$。

## 结论

用以下两个情形之一。

* $\int_0^1 w(u)\,du/u^2<\infty$。此时令 $c=0$，特别包含快速反向首能级 $d<2$。
* 快速支的 $d=2$。此时令 $c=c_Y$。

则对每个整数 $j\ge1$，
$$
  \boxed{\quad
       \lim_{r\downarrow0}\frac{I_{j,X}(r)}{r^{2j+1}K_X(r)}
          = \frac{(1/2)_j^2}{(1)_{2j}}
             \left[\frac{4j}{j+1}\frac{\Delta}{C_T}\mathcal B_X
                                            -\pi^3 c\right] .
  \quad}                                                            \tag{1}
$$
$(a)_j=a(a+1)\cdots(a+j-1)$。等价地，令 $H(v)=\lambda(v)^j$，右端为
$$
       -\frac{\Delta\,\mathcal B_X}{8 C_T}
                           \int_0^1 H''(v) B_{5/2}(v)\,dv
           -\pi^3 c\int_0^1 H(v) B_{1/2}(v)\,dv .                   \tag{2}
$$
在[单条线段式](../../light/single.md)的额外前提下，这给出 $P_X(r,v)/(r K_X(r))$ 的全部多项式矩极限，即
$$
       \frac{\Delta\,\mathcal B_X}{8 C_T} B_{5/2}(v)
                      -\pi^3 c\, G_{1/2}(v),                       \tag{3}
$$
其中 $-G_{1/2}''=B_{1/2}$ 且两端为零。仅指逐个多项式测试，并未取得逐点或任意连续测试的收敛。(3) 首项来自应力的全部最高自旋后裔。若仅保留自旋二，这份多项式矩会被误认成中点的质量。

## 应力后裔在 $Q$ 上的二磁系数

固定偶数 $\ell\ge2$。用 $\mathcal P_\ell$ 表单位方向 $e$ 上的 $\ell$ 次球谐投影。记
$$
  A_\ell(e)=\mathcal P_\ell\big[e_i e_j\,
                   (e\cdot\partial)^{\ell-2}T_{ij}(0)\big],\qquad
             \mu_n=\int_0^1(v-1/2)^n B_{5/2}(v)\,dv .
$$
先在 $Q$ 上计算。归一磁对 $O_e(r)=Q(-re/2)Q(re/2)/K_Q(r)$ 的 $\ell$ 次球谐在能量 $\ell+1$ 的投影为
$$
        c_\ell r^{\ell+1} A_\ell(e),\qquad
             c_\ell=-\frac{3\Delta}{8\pi C_T}\,
                                \frac{\mu_{\ell-2}}{(\ell-2)!}.       \tag{4}
$$
按[高自旋排除](../current.md)，这个投影只可能落在该一份最高自旋应力后裔中。与远应力配对就能确定系数。下面在固定远点 $x$ 对单位方向的最高次数作计算。

令 $u=re$，$D_\pm=|x\pm u/2|^2$，$N=(|x|^2+u^2/4)u-2(x\cdot u)x$。由[应力三点 (3)](../../radial/coefficient.md)，把 $\langle T_{ij}(x)O_e(r)\rangle_Q$ 除以 $r$，所得为 $-3\Delta/(8\pi)$ 乘
$$
      \frac{N_iN_j}{D_+^{5/2}D_-^{5/2}}
                  -\frac{u^2\delta_{ij}}{3D_+^{3/2}D_-^{3/2}} .
$$
这是 $u=0$ 附近的解析式。每个齐次项的最高球谐可在复零锥 $u^2=0$ 上核对，各次项相差 $u^2$ 的倍数时最高球谐相同。写 $I(x)=I-2xx^\top/|x|^2$，$s=x\cdot u/|x|^2$。上式在零锥上化为
$$
           \frac{(I(x)u)_i(I(x)u)_j}{|x|^6}(1-s^2)^{-5/2}.
$$
另一方面，由[应力二点 (2)](../../radial/coefficient.md)，
$$
  \frac{u_a u_b}{C_T}
            \langle T_{ij}(x)T_{ab}((v-1/2)u)\rangle_Q
    =\frac{(I(x)u)_i(I(x)u)_j}{|x|^6}
                        (1-2(v-1/2)s)^{-5}
$$
在同一零锥成立。对 $B_{5/2}(v)$ 平均，右侧正好恢复上一式。确实对 $v$ 积分的最后因子等于 $(1-s^2)^{-5/2}$，可由两分母的 Beta 参数积分或幂级数验证。取 $\ell$ 齐次项即有 (4)。所得远配对不恒零，因为 $\ell-2$ 偶且幂级数该项非零。这里归一磁对除以 $r$ 后，原能量 $\ell+1$ 的项正好为 $\ell$ 次。

## 实际切线上的首项

下文 $O_e(r)$ 及 $A_\ell$ 均换成 $X$ 上的插入。$T$ 的点导数在任意小壳上的代表和 $R^{-\ell-1}$ 上盖由[点插入 (1)–(2)](../../local/point.md)给出。对每个固定 $\ell$，有
$$
 \begin{aligned}
     \mathcal P_\ell O_e(r)
          &= a_\ell(r) r^{\ell+1} A_\ell(e)+U_{\ell,r},\\
     a_\ell(r)&\longrightarrow c_\ell,\qquad
     \|E_X[U_{\ell,r}\mid\mathcal E_R]\|_2
                     \le C_\ell(r/R)^{\ell+1+\gamma_\ell}
            \quad (r<R\le r_{0,\ell})
 \end{aligned}                                                       \tag{5}
$$
对某些 $\gamma_\ell,r_{0,\ell}>0$ 成立。第一式按半径 $r$ 球外的配对使用。

说明如何采用[自旋二 (2)–(4)](shear.md)的秩一证明。固定 $e$，限制翻号偶、极张量自旋 $\ell$、在固定 $e$ 的正交群下不变的部分。每一份自旋 $\ell$ 仅给一条轴向线。报告几何为同心球壳，全部算子保持这份投影。于是该稿两壳比较给跨倍率 $m$ 的首两个奇异值上极限分别为 $C_\ell m^{-\ell-1}$ 和 $C_\ell m^{-\ell-1-\delta_\ell}$ 的上盖，因 $Q$ 只有一份 (4) 且谱离散。取 $D_r$ 为 $r^{\ell+1}A_\ell(e)$ 在半径 $r/2$ 球外的条件代表。外测试 $G_R$ 取同一轴向的 $\mathcal P_\ell O_e(4R)$，每个方向用各自两枚小壳，投影后仍有统一二次上盖。按 (4)，$Q$ 上 $E[A_\ell(e)G_1]\ne0$，因为径向反演把以原点为心的一对反到一对相同轴向的磁点。在 $X$ 上按尺度趋于 $Q$，点导数的配对连续，由[分离连续性](../../trace/compact.md)与更高阶导数一致上盖即得。因此 $m^{\ell+1} E[D_rG_{mr}]$ 有非零极限。

余下直接把自旋二稿中的幂三换成 $\ell+1$，用这个 $D_r$ 和 $G_R$ 在每步消去第一项。取该稿末段的 $C_{J(r)}(r)$ 为 $a_\ell(r)$，保留到末步的系数，故余项上盖不含 $|a_\ell(r)-c_\ell|$。固定步数后先取 $r\to0$，再令步数趋无穷，(4) 确定极限系数。得到 (5)，不要求不同 $\ell$ 共用收敛速度。

## 每个调和次数的积分

取 $n$ 为垂直于 $e$ 的任意单位实向量，$z=e+i n$，$h_\ell(x)=(z\cdot x)^\ell$。写
$$
      C_\ell(r)=\int_{\mathbb R^3}
                       h_\ell(x)\langle\Theta(x)O_e(r)\rangle_X dx .
$$
在 $x$ 上先取球面平均，最后去大半径截断。$C_0$ 同[短距稿](short.md)。$\ell\ge2$ 偶时，将 $O_e(r)$ 换成 $\mathcal P_\ell O_e(r)$ 不改变积分，因为该角积分关于 $e$ 已是纯 $\ell$ 次。我们证明
$$
  \boxed{\quad
    \lim_{r\downarrow0} \frac{C_\ell(r)}{r^{\ell+1}}
       =\frac{\Delta\,\mathcal B_X}{8 C_T}
                 \ell(\ell-1)\mu_{\ell-2}
            +\pi^3 c\int_0^1 (v-1/2)^\ell B_{1/2}(v)\,dv .
  \quad}                                                            \tag{6}
$$
$\ell=0$ 时也成立，第一项读零。

固定 $M$ 足够大。在 $Mr<u=|x|\le r_{0,\ell}$ 每个二幂带中，(5) 后一项对 $C_\ell(r)/r^{\ell+1}$ 的费用至多
$$
              C_\ell\,\frac{w(u/8)}u(r/u)^{\gamma_\ell}.
$$
这是体积 $u^3$、调和权 $u^\ell$、点迹的 $C u^{-3}w(u/8)$ 和余项条件范数之积再除 $r^{\ell+1}$。二幂带上固定倍径的改变可将 $u/8$ 改成 $u/16$。因 $w(u)=O(u)$，总上盖为 $C_\ell M^{-\gamma_\ell}$。在更大距离，将余项先给定 $r_{0,\ell}/4$ 球外，再以[角动量 (1)](../../../20261211-scale-rigidity/mirror/boost.md)取严格高于 $\ell$ 的一个混合指数，带和为 $O_\ell(r^{\gamma_\ell})$。这是[短距稿 (8)](short.md)的同一次序。

在 $u<Mr$，用短距稿 (6)。第一种情形给 $o_M(1)$，第二种情形先用 $x=ry$ 和[点迹短距极限](../limit.md)，再送 $M\to\infty$，给 (6) 最后一项。具体地，对于 $h_\ell$ 仍可用短距稿末节的两分母参数公式。为处理任意 $\ell$，先加 $e^{-\epsilon|y|^2}$，再用
$$
   \frac1{(|y-(v-1/2)e|^2+v(1-v))^2}
    =\int_0^\infty t\exp[-t(|y-(v-1/2)e|^2+v(1-v))]\,dt .
$$
关于 $y$ 的 Gaussian 积分以 $t(v-1/2)e/(t+\epsilon)$ 为中心，调和多项式平均取中心值。积分绝对值有 $C_\ell t^{-1/2}e^{-t v(1-v)}$ 上盖，对 $v,t$ 可积。送 $\epsilon\downarrow0$ 得 $\pi^3$ 乘 (6) 所用的 Beta 矩。此 Abel 极限与球截断相同，因为远球面上两分母倒数的 $\ell$ 阶角投影为 $O_\ell(|y|^{-4-\ell})$，直接按 $1/|y|$ 展开即可。

## 全距离应力项

在 (5) 首项的配对里，可于角积分后去掉 $A_\ell(e)$ 中的球谐投影。余下为
$$
   \int h_\ell(x)(-e\cdot\partial_x)^{\ell-2}
                  \left\langle\Theta(x)T_{ee}(0)\right\rangle_X dx .
$$
取平滑的内外球截断，对全部导数分部，由 $z\cdot e=1$ 得
$$
 \begin{aligned}
   &\frac{\ell!}2\int h_2(x)
                      \langle\Theta(x)T_{ee}(0)\rangle_X dx\\
   &\hspace{2em}
        =\frac{\ell!}2\frac{8\pi}{15}\int_0^\infty u^4 B(u)\,du
        =-\frac{\ell!}2\frac{2\pi}3\,\mathcal B_X ,
 \end{aligned}                                                       \tag{7}
$$
这里 $B$ 是[短距稿 (4)](short.md)的径向系数。导数落在截断上时，合并权的绝对值至多 $C_\ell u^2$，而该稿的守恒公式给出 $A,B$ 在零端为 $O(u^{-4})$，大端为 $O(u^{-6})$，故两端贡献消失。在前面各段采用相同的平滑分界即可，例如近段在 $|x|\le Mr$ 上为一，在 $|x|\ge2Mr$ 上为零，中段保留其补。近段 $M\to\infty$ 的极限不变，远端由角上盖允许平滑，因而 (7) 无需先知道被求导核在小端的绝对可积性。乘 (4) 的 $c_\ell$ 即得 (6) 的第一项。

## 合成多项式

按[调和矩 (1)](../../midpoint/harmonic.md)，将 $\lambda(v)^j=(1/4-(v-1/2)^2)^j$ 按 $v-1/2$ 展开，每个 $\ell$ 次项换成 $h_\ell(x)r^{2j-\ell}$，再取负号。由 (6) 得 (2)。利用
$$
     \int_0^1\lambda(v)^k B_h(v)\,dv
                     =\frac{(h)_k^2}{(2h)_{2k}},\qquad
      -H''(v)=j\left[2(2j-1)\lambda^{j-1}-(j-1)\lambda^{j-2}\right],
$$
化简即得 (1)，其中 $j=1$ 时忽略末项。特别 $j=1$ 给 $\Delta\mathcal B_X/(4C_T)-\pi^3 c/8$，与[直接计算](short.md)一致。

在单条线段公式的输入下，$I_{j,X}(r)/r^{2j}=-\int H''(v)P_X(r,v)\,dv$。由[中点稿末节](README.md#中点读数的另一份逼近)，这些 $-H''$ 张成所有关于中点对称的多项式，奇部由对称性为零。对 $G_{1/2}$ 作两次分部，便得到 (3)。
