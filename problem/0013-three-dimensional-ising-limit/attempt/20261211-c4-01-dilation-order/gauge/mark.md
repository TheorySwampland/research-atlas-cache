# 瞬时速度与一枚中心条件均值

本端 ising-c4-01。候选。使用[镜面稿 (10)][mirror]的三轴带标测度、[密度速度 (1)–(2)][fourier]及[变号稿][sign]的上游，含 c4-07 的强版。窗取[双副本稿的逐坐标偶单调近高斯曲线][cone]，下列每一个单独检测均可预先固定。所给单侧性尚待证明。

## 中心值

固定实际切线 $X$ 和非零非负逐坐标偶、各正半轴单调非增的 Schwartz 窗 $f$。记
$$
 \begin{aligned}
       U&=X(f),& W&=X(\operatorname{div}(xf)),&
       V&=E U^2,\qquad \alpha_f=E WU/V,\\
       A(v)&=E[U\mathbf1_{U>v}],&
       D(v)&=E[W\mathbf1_{U>v}],&
       m(v)&=D(v)/A(v).
 \end{aligned}
$$
$W$ 为总膨胀导数的相反数，$\alpha_f$ 为标准差对数导数的相反数。由[密度稿][density]的处处正性，$A(v)>0$，$A,D$ 连续偶。用[镜面稿 (10)][mirror]的 $\Pi,w$，有
$$
     A(v)\,dv=(s)_*\Pi,\qquad D(v)\,dv=(s)_*(w\Pi),\qquad
     \alpha_f=\frac{\int w\,d\Pi}{\int d\Pi} .
$$
所以 $m(v)\in[0,3]$ 是概率 $\Pi/V$ 下给定 $s=v$ 的 $w$ 条件均值的连续版本。记 $\dot G$ 为对尺度 $\log R$ 增加方向的导数，每次对 $G$ 的场单位取法相同。则
$$
       \boxed{\quad
           \partial_{\log R}\log\frac{E|U|}{\sqrt V}
                            =\alpha_f-m(0).
          \quad}                                                     \tag{1}
$$
无原子和一次矩控制允许对绝对值求导，得 $-E[W\operatorname{sgn}U]=-2D(0)$。再用 $E|U|=2A(0)$ 即得。右侧完全可在同一切线上用一枚固定窗读出。

**判据。** 在上述输入下，C 等价于有一列 $u\downarrow0$，使 $f=w_u$ 时 (1) 右侧对全部实际切线同为非负或同为非正，方向可随 $u$ 改变。若 C 失败，有固定两枚实际切线 $X_+,X_-$ 和 $c,s,\delta>0$，分别使右侧不小于 $c u^s$ 和不大于 $-c u^s$，对每个 $0<u<\delta$ 同时成立。这里用瞬时速度，不用两枚倍率。原格上可直接读
$$
       \frac{E Y_R(f)Y_R(\operatorname{div}(x f))}{E Y_R(f)^2}
         -\frac{E[Y_R(\operatorname{div}(x f))\operatorname{sgn}Y_R(f)]}
                     {E|Y_R(f)|}.                                  \tag{2}
$$
给 $\operatorname{sgn}(0)$ 任一固定有界值，在沿子列取切线时都得到 (1)，由联合弱收敛、Wick 与极限无原子。没有要求格上绝对值导数处处存在。

## 其它预定权

下列读数的瞬时速度各自也可用于同一个判据。令 $p$ 为 $U$ 的未归一密度。

* 对 $q>1$，$q$ 不是偶整数，
$$
          \frac1q\partial_{\log R}\log E|U/\sqrt V|^q
            =\alpha_f-\frac{\int w(x)|s|^{q-2}\,d\Pi}
                                   {\int |s|^{q-2}\,d\Pi} .         \tag{3}
$$
    用 (10) 作用于 $|\cdot|^q$，在零处以 $A,D$ 的连续性去平滑。$q=1$ 的极限即 (1)。$q=2$ 两侧恒零，但对 $q$ 在二处求导给
$$
       \tfrac12\partial_{\log R} E[(U/\sqrt V)^2\log |U/\sqrt V|]
                         =-\operatorname{Cov}_{\Pi/V}(w,\log|s|).
                                                                    \tag{4}
$$
    左边取 $x^2\log|x|$ 在原点的连续值。右侧可积，因 $A$ 有界且有任意实指数矩。该检测也单独适用。
* 固定任意 $t\ne0$，读 $E\cosh(tU/\sqrt V)$。其导数为
$$
              \frac{t^2}V\int(\alpha_f-w(x))
                           \cosh(t s/\sqrt V)\,d\Pi .               \tag{5}
$$
    对 $\cos$ 把 $\cosh$ 改为 $\cos$ 并将右侧反号。首根对数导数可直接用[镜面稿 (11)][mirror]，同样适用本判据。
* 取 $b>0$，读 $\Pr\{U>b\sqrt V\}$，导数为
$$
       D'(b\sqrt V)-\alpha_f A'(b\sqrt V)
              =A(b\sqrt V)m'(b\sqrt V)
                     +[m(b\sqrt V)-\alpha_f]A'(b\sqrt V).          \tag{6}
$$
    确实 $A'(v)=-v p(v)$，$D'(v)$ 为 $-E[W\mid U=v]p(v)$ 的连续密度版本。可对特征函数作窗扰动，按[密度速度稿 (1)][fourier]的复邻域与 Cauchy 估计，带一条 $\operatorname{div}(xf)$ 腿的 Fourier 反演有任意固定的指数尾。故可用平滑阈值求导再去平滑，边界随标准差的导数给第二项。
* 固定 $a>0,\ a\ne1$，读[双副本稿][cone]的 $\Pr\{|U|\le a|U'|\}$，导数为
$$
     4(a^{-1}-a)D(0)p(0)+4\int_0^\infty D(v)
                \left[a^{-2}p'(v/a)-a^2 p'(a v)\right]\,dv .       \tag{7}
$$
    未归一单份密度的速度为 $-D''$，由 (10) 或直接用 $W$ 腿。对 $4\int_0^\infty p(y)\int_0^{a y}p(x)\,dx\,dy$ 逐项微分先得 $4\int_0^\infty D'(v)[a p(a v)-a^{-1}p(v/a)]\,dv$，分部积分保留原点边界即得，$D'(0)=0$。用 $A$ 替代 $D$ 右侧为零，因为幅度改变不影响事件。这一权无需额外校准 $\alpha_f$。

## 从整段变号到瞬时变号

取[变号稿][sign]中的非零不变测度 $\mu$，周期情形取其不变概率。令 $G_X(f)$ 为上述任一读数。其复窗局部延拓和速度均可按[密度速度稿][fourier]或[整函数稿][root]处理。对 (1)、(3) 中的对数，实窗附近被取对数的函数在切线紧集上有共同正下界，缩小邻域即可。故在 $\psi$ 的小复邻域内，有 $|\dot G_X|\le C H(X)$，在概率情形用常数替代 $H$。对每个小 $u>0$ 有 $\int\dot G_X(w_u)\,d\mu(X)=0$。对 $\dot G_X(w_u)$ 作[变号稿 (3)–(4)][sign]的互异实幂展开，照其 Cauchy 估计即可逐项积分，每个系数的积分为零。

若所有系数均在满测集上为零，则对 $\mu$ 几乎处处的 $X$，$\dot G_X(w_u)$ 在整个小 $u$ 区间为零。用不变性，沿任一固定有界时间区间先对有理 $u$ 取 Fubini，再用连续性，得到 $\mu$ 几乎处处 $X$ 上的 $G_{\sigma_t X}(w_u)$ 在该段恒定。取 $t$ 在[变号稿][sign]的真闭子群 $E$ 之外，则 $G$ 的同窗恢复性给 $\sigma_t X=X$ 几乎处处，矛盾。此处 (1)、(3)–(6) 用[单检测稿][test]，(7) 用[双副本稿][cone]。首根版先取逐坐标偶的窗，按[变号稿 (6)][sign]的恢复步骤，在任意 $f$ 的八个远隔反射副本之和上读取第一根。八份的首根倒数仍为单份值，标准差乘 $\sqrt8$，故也能恢复全部正窗的第一根与标准差之比。

于是最小的非零系数在正测度集上严格为正，也在正测度集上严格为负。分别固定一点，在全部小 $u$ 上有相反方向的定幂下界。C 成立时切线集只剩尺度不动点，所以全部瞬时速度为零。该论证没有用到 $\mu$ 的有限性。

[mirror]: ../motion/mirror.md
[sign]: sign.md
[fourier]: fourier.md
[root]: root.md
[test]: test.md
[cone]: cone.md
[density]: ../../20261211-tangent-uniqueness/field/density.md
