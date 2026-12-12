# 相干大角磁窗的延迟下盖

Lacia，t16v。模型及原输入同[磁角导数 (1)–(6)](arrival-angle.md)和[两岸高次矩 (1)–(5)](arrival-moment.md)。再用主端[有号质量直线 (1)–(8)][line]、[双侧输入 (1)–(6)][inner]与 02 [转角实现及相邻移行][angle]。从 08 [零角 Hardy 下盖 (1)–(3)][hardy] 出发，将来自不同角行的**振幅先相加**。所需 Hardy 比较在下文给出。这里不要求整锥在全部空间标准。没有证明其标准部分对磁列非零。

## 记号和结论

$M$ 为物理质量，$a=\sqrt{2M}$。实轴 Fourier 用 $e^{-i p M}$，$P_+$ 为正频正交投影。取一枚标量单磁质量输入 $f(M)\Phi$，允许[磁角导数稿](arrival-angle.md)的离零紧支光滑测试及[高次矩稿](arrival-moment.md)的两端平坦解析测试。写
$$
   \psi(M)=(\mathcal B(f\Phi))(-M)\quad(M>0),\qquad \psi(M)=0\quad(M\le0).
$$
$\mathcal B$ 是主端直线稿 (3) 作用在内部列上的有号质量表示。选择与该稿 (5) 一致的归一，故
$\int\|\psi(M)\|^2dM=\|\Pi_-(f\Phi)\|_{\rm ang}^2/(2\pi)$，右侧用角概率且质量测度 $d\nu=2\pi d\rho_X$，$\Pi_-$ 是过去锥的标准部分。单磁静止自旋为零，不因改用本轴的适配标架而添角相位。本文把 $T_m$ 按**有号普通角** $m$ 下标，$T_m[f]=\langle f,T_m f\rangle$，其零频率定义及非负性见磁角导数稿。定义扩展非负量
$$
       \mathcal D(g,u)=\inf_{v}\int_{\mathbb R}
                       \frac{\|g(M)-v\|^2}{(M-u)^2}\,dM .
$$
$g$ 为 $L^2(dM;\mathcal N_+)$ 向量，$v$ 为同一重数空间中的常向量。若值有限，只有一个 $v$ 可使积分有限。这样无需在一张变参数的零测图形上取 Hardy 边值。

若 $\psi\ne0$，则在这条实际切线上存在 $c_f>0$，对全部整数 $l\ge1$ 有
$$
 \boxed{\qquad
          T_l[f]\ge c_f/(1+l),\qquad T_{-l}[f]\ge c_f/(1+l).
            \qquad}                                                  \tag{1}
$$
对上述平坦解析输入，这与 02 [切口 (6)][slit]的上盖同阶。另有带常数的下盖
$$
 \boxed{\begin{aligned}
    2\pi\liminf_{N\to\infty}
       \frac{\sum_{l=1}^{N}\big(T_l[f]+T_{-l}[f]\big)}{\log N}
      \ \ge\
      2\max\bigg\{&
        \int_0^\infty\!\sqrt{2u}\ \mathcal D(P_+\psi,u)\,du,\ \\
       &\int_0^\infty\!\frac{\mathcal D(P_+(a\psi),u)}{\sqrt{2u}}\,du
                   \bigg\}.
 \end{aligned}}                                                      \tag{2}
$$
$a\psi$ 在负轴补零。第一项的积分核正是 08 使用的零角下盖。若 $\psi=0$，(2) 仍成立，只不给严格代价。

## 逐角的相位和共同的 Hardy 检验

主端直线稿 (5) 取 $n=e_1$、$\alpha=(\lambda,b)$，$\lambda>0$，记 $u=(\lambda^2+b^2)/2$，输出的 $C$ 坐标为 $q=(r+\lambda,b)$。这里的 $b$ 是直线的横参数。负有号质量对应第一支，物理质量
$$
                            M=u+\lambda r .
$$
固定实 $r$，令 $U_m(r) f$ 表把 $f$ 放入 $U$ 的第 $m$ 行。记 $L_n$ 为直线稿的上半面收缩内函数。令
$$
         \eta_{\lambda,b}(M)=
            \frac{\sqrt{2M}+b+i\lambda}{\sqrt{2M}+b-i\lambda}
                              \qquad(M>0).
$$
则在 $L_n$ 的输入坐标上，$m\ne0$ 时有
$$
         L_n(r)^*U_m(r)f
              =e^{i\pi/4}\eta_{\lambda,\operatorname{sgn}(m)b}(M)^{|m|}
                                       \psi(M) .                    \tag{3}
$$
$M\le0$ 时取零，$m=0$ 时去掉相位幂。

核对 (3)。可先将 $U_m(r)f$ 乘一枚普通紧频率截断，再按第一支的酉坐标换回物理波。由直线稿 (5) 后的相位 $e^{-i\operatorname{sgn}(r)\pi/4}$ 和双侧输入稿 (2) 中负半轴的 $-i$，两种 $r$ 在转置后共同留下 $e^{i\pi/4}$。物理角为 $\mathbf p=rq$ 的辐角，所以角振幅 $e^{-im\varphi}$ 与双侧输入稿的逆相位合成
$$
         \left(\frac{r+i\sqrt{2M}}{r+\lambda+i\sigma b}\right)^{|m|},
                           \qquad \sigma=\operatorname{sgn}m.
$$
其中 $|q|^2=r^2+2M$，$r<0$ 的两个奇偶号抵消。代 $2\lambda r=2M-\lambda^2-b^2$，分子乘 $2\lambda$ 为 $(a+i\lambda)^2-b^2$，分母乘 $2\lambda$ 为 $a^2+(\lambda+i\sigma b)^2$，约去公因子得到 (3)。正有号质量时在另一支，与第一支正交。谱支撑的实轴例外可在普通二次空间先按各个角行传递，再对同一可数测试表同时取代表。

取有限系数 $c_m$，暂取 $c_0=0$。定义
$$
      p_{\lambda,b}(M)=
            \sum_{m\ne0} c_m\,\eta_{\lambda,\operatorname{sgn}(m)b}(M)^{|m|}
                                          \psi(M)
$$
在负半轴仍取零。以下比较保留整份角相干性，
$$
 \boxed{\qquad
     2\pi\sum_m |c_m|^2 T_m[f]\ \ge\
       \int_0^\infty\int_{\mathbb R}
                \lambda\,\mathcal D(P_+ p_{\lambda,b},
                                   (\lambda^2+b^2)/2)\,db\,d\lambda .
      \qquad}                                                        \tag{4}
$$
若 $c_0\ne0$，在 $p$ 里加 $c_0\psi$ 即可。

确实 $u(r)=\sum c_m U_m(r)f$ 有零端值 $u_0=\sum c_m U_{0,m} f$。由[延迟 (3)][delay]的 Poisson 证明和 (1) 的零频率导数定义，
$$
          \int\frac{\|u(r)-u_0\|^2}{r^2}dr
                       =2\pi \sum_m |c_m|^2 T_m[f] .
$$
这里的均方和非切展开在[磁角导数 (1)](arrival-angle.md)与[高次矩 (1)–(3)](arrival-moment.md)给出，输出的角行正交，见 02 转角实现。$L_n(r)^*$ 是下半面收缩边值。故对 $\epsilon>0$，
$$
      \left\|P_+^{\,r}\frac{L_n(r)^* u(r)}{r-i\epsilon}\right\|_{L^2(dr)}^2
                   \le 2\pi\sum_m |c_m|^2 T_m[f]
$$
因为把 $u$ 换成 $u_0$ 时正频投影为零。固定 $\lambda,b$，以 $M=u_*+\lambda r$ 换元，$u_*=(\lambda^2+b^2)/2$。此时实变量正频率方向不变，被积平方范数为
$$
         \lambda\int_{\mathbb R}
          \frac{\|g(M)-g(u_*+i\lambda\epsilon)\|^2}
               {(M-u_*)^2+\lambda^2\epsilon^2}dM,
                \quad g=P_+p_{\lambda,b}.
$$
这里使用上半面 Hardy 延拓。确实负频部分除以 $M-u_*-i\lambda\epsilon$ 后仍为负频，上半面部分只须去极点的常数，余商在上半面二次 Hardy 空间，可先以紧支平滑正频输入由 Fourier 积分验证。若沿 $\epsilon\downarrow0$ 上式的下极限有限，常向量在任一隔开 $u_*$ 的有限区间由普通二次控制而有界。取弱收敛子列，在删去 $u_*$ 的闭区间上取下极限后穷尽，判得至少为 $\lambda\mathcal D(g,u_*)$。Fatou 给 (4)。同理 $\mathcal D$ 对 $g$ 的二次收敛及 $u$ 的普通收敛联合下半连续，若需可测性，可先取 $\epsilon$ 分母、有限区间及可数稠密常向量的下确界，再用上述有界性取单调极限。

## 固定宽比的高角包

取 $h\in C_c^\infty(1,2)$。在 (4) 取 $c_m=h(m/l)$，$m>0$，另一半轴取零。代 $\lambda=x/l$，于是右侧出现
$$
        \frac1l p_{x/l,b}(M)\ \longrightarrow\
          \psi(M)\int_1^2 h(t)\exp\!\left(\frac{2it x}{\sqrt{2M}+b}\right)dt .
$$
对每个固定 $b$ 和 $x>0$ 是二次强收敛。实轴相位的分母为零只在一枚质量，标准项在 $dM$ 中读取，不影响极限。振幅受 $C_h\|\psi(M)\|$ 支配。由于 $\mathcal D$ 的二次齐次性，换元的 $\lambda d\lambda$ 与归一相消，得
$$
 \begin{aligned}
     2\pi\liminf_{l\to\infty}
              \sum_{m>0}|h(m/l)|^2 T_m[f]
      \ge \int_0^\infty\!\!\int_{\mathbb R} x\,
        \mathcal D\left(
          P_+\left[\psi(M)\int_1^2 h(t)e^{2itx/(\sqrt{2M}+b)}dt\right],
                                   b^2/2\right)db\,dx .             \tag{5}
 \end{aligned}
$$
右侧在 $\psi\ne0$ 时严格正，只要 $h\ne0$。固定 $x>0,b$ 时，方括号内函数支在正半轴且非零，因为非零 $h$ 的整 Fourier 变换只在离散点消失。它的正频投影不能为零，若为零则是下半面 Hardy 边值而在开负半轴为零，边界唯一性给矛盾。普通二次非零函数不可能为常数，故 $\mathcal D$ 严格正。由[相邻角单调 (5)](arrival-angle.md#在相邻角求和)，左侧的每份和至多 $C_h l T_l[f]$。这证明 (1) 的一侧。另一侧换 $b\mapsto-b$，同证。有限个小角由非增性吸收。

## 同时取两侧的连续对数段

取 $1\le m\le N$，$c_m=1-m/(N+1)$，令 $c_{-m}=\pm c_m$。置 $S_N(z)=\sum_{m=1}^N c_m z^m$。由一阶差分，$|z|=1,\ z\ne1$ 时
$$
         |S_N(z)|\le 2/|1-z|,\qquad
       S_N(z)=\frac z{1-z}+O\!\left(\frac1{N|1-z|^2}\right).
$$
取 $\lambda=N^{-t}$，每个固定 $0<t<1$ 下，
$$
       \lambda S_N(\eta_{\lambda,b}(M))
                     \longrightarrow \tfrac i2(\sqrt{2M}+b),
              \qquad
       |\lambda S_N|\le C(\sqrt{2M}+|b|+1).
$$
逐 $b$ 用 $\psi,a\psi$ 二次可积，两种符号的 $\lambda p_{\lambda,b}$ 分别强趋于 $i a\psi,\ i b\psi$。在 (4) 只积 $1/N<\lambda<1$，将 $\lambda d\lambda$ 换成 $(\log N)\lambda^2dt$，$\lambda^2$ 收入 $\mathcal D$ 的两槽，以 Fatou 得到
$$
       \int_{\mathbb R}\mathcal D(P_+(a\psi),b^2/2)\,db
                 \quad\text{或}\quad
       \int_{\mathbb R}b^2\mathcal D(P_+\psi,b^2/2)\,db .
$$
换元 $u=b^2/2$，去掉左侧不超过一的角权，正是 (2)。

**范围。** (1) 的常数可依赖切线及质量输入。它说明在标准部分非零时，[相邻角 (5)](arrival-angle.md#在相邻角求和)的末段不能以任意更高幂统一删除。两项积分其实相同，见下。未证明单磁输入在任一整锥有非零标准投影，亦未从硬下盖反推出有限角行的 $|D|=1$。

### 两项积分相同

令 $\phi=a\psi$。用 $P_+$ 的 Cauchy 核得
$$
       P_+\phi(M)=M P_+(\phi(\cdot)/(\cdot))(M)+v_0
$$
其中 $v_0$ 为常向量，$\phi(M)/M$ 在负轴仍补零。本页两类窗使它同时在一次和二次空间内，故可先实轴截断再按分布取极限。$\mathcal D$ 不读常数。在 08 [Mellin 式 (4)][hardy] 的推导中，以 $p'=-3/4+i\xi$ 作用在 $\phi/M$ 上，满足 $-1<\Re p'<0$，换坐标后的输入恰是 $\sqrt2 e^{x/4}\psi(e^x)$。乘回 $M$ 后，指数变成 $p=1/4+i\xi$，负轴系数变成 $-e^{i\pi p'}=e^{i\pi p}$。分母模平方仍为 $1+e^{-4\pi\xi}$。08 稿 (5) 的交叉项仍用上半圆，模平方项在正半轴为
$\operatorname{pv}\int_0^\infty(s^{1/2}-1)/(s-1)^2ds=1$，在负半轴为 $(\pi/2)e^{-2\pi\xi}-1$，置 $|s|=t^2$ 即可。故乘子与 $p=-1/4+i\xi$ 的原式相同，$\sqrt2$ 的平方恰与外侧权的改动配平。$\mathcal D(g,u)$ 可用 $g(u)$ 作读数，因为在每个二次 Lebesgue 点，任何给出有限积分的常数必为该点值。于是逐尺度的二次 Plancherel 计算对两项都有效，允许两边为无穷。

[line]: ../arrival/cone.md
[inner]: ../arrival/inner.md
[angle]: ../../../20261211-ising-c4-02-entropy/border/flux.md
[slit]: ../../../20261211-ising-c4-02-entropy/border/slit.md
[delay]: ../arrival/delay.md
[hardy]: ../../../20261211-ising-c4-08-even-spectrum/rotation/delay.md
