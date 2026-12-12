# 各排名的方向权尾与远端磁荷

本端 ising-c4-01。候选。用[最佳下盖稿 (3)][sharp]的正实部表示、[所有正窗的有场方差下盖][pack]、[一致亏量 (4)][gap]及 t13s [全排名严格 Rayleigh][ray]。本页控制一条实际切线内全部探测方向的尾质量。远端和自配对的尾在多尺度上分离。未据此锁定跨格距的伸缩常数。

## 权和尺度

取非零非负 Schwartz 窗 $f,g$，实际场切线 $X$，记
$$
      y_n=y_n(X,f),\qquad F_n=1/y_n,\qquad
      G(f,g)=E X(f)X(g),\qquad
      m_g(t)=\frac{E[X(g)e^{tX(f)}]}{E e^{tX(f)}} .
$$
正根均单纯，下标按正根递增。定义
$$
       b_n(g)=2 F_n\,D_g F_n,\qquad
       L_g(t)=\sum_{y_n>t} b_n(g).
$$
第一式也可读作第 $n$ 枚倒根平方关于窗的方向导数。另允许 $g=\infty$，此时 $m_\infty(t)=Q_X(tf)$，$b_n(\infty)$ 用[带权热谱 (1)][magnetic]的留数权，$G(f,\infty)=\int f$。则
$$
       b_n(g)\ge0,\quad \sum_n b_n(g)=G(f,g),\qquad
       \frac{m_g(t)}t=\sum_n b_n(g)\frac{y_n^2}{t^2+y_n^2}.
                                                                    \tag{1}
$$
普通方向可直接由[最佳下盖稿 (3)][sharp]比较留数。若 $Z(z)=E e^{zX(f)}$，沿窗微分得 $D_gZ(z)=z Z(z)m_g(z)$。代入单根的隐函数公式得 $\operatorname{Res}_{iy_n}m_g=D_g F_n/F_n$。特别是 $b_n(f)=2F_n^2$。$g=\infty$ 的权是把非负远窗按零场远二点归一后的逐项极限，先固定根的围道再送远端，由 t13s [磁荷传递 (3)][charge]。对 $f$ 光滑紧支，远端每一项严格正。

对一切 $t>0$、$\lambda\ge1$ 有
$$
 \boxed{\quad
        \frac{2}{15}\frac{m_g(t)}t\le L_g(t)\le 2\frac{m_g(t)}t,
        \qquad
        L_g(\lambda t)\ge\frac1{15\lambda} L_g(t).
       \quad}                                                       \tag{2}
$$
右边第一项用 $y_n>t$ 时的核大于一半。对 $y_n\le t$，将 $t$ 换成 $3t$，核至多乘 $1/5$。而 $m_g$ 非减，所以
$$
          \frac{m_g(t)}{3t}
              \le\frac{m_g(3t)}{3t}
              \le\frac{m_g(t)}{5t}+L_g(t).
$$
这给第一项的下盖，再用单调性得到第二项。没有对任何固定排名的零点间距作假设。

## 自配对保留比一次幂更大的尾

由[打包稿 (2)][pack]对所有正窗的统一下幂，有模型常数 $\delta>0$ 使
$$
       \boxed{\qquad L_f(\lambda t)
                    \ge \tfrac1{15}\lambda^{-1+\delta} L_f(t).
                      \qquad}                                      \tag{3}
$$
若 $M$ 是任意正整数，在 $t=y_M$ 处还有
$$
        \sum_{n>M} F_n^2
            \ge \frac{2}{15}\sum_{n\le M}\frac1{y_M^2+y_n^2}
            \ge \frac{M}{15}\,F_M^2 .
$$
最后一式对所有排名同时成立。对任意非零非负方向，(2) 也给
$$
               \sum_{n>M} b_n(g)
                  \ge\frac{2}{15}\sum_{n\le M}
                                  b_n(g)\frac{y_n^2}{y_M^2+y_n^2}.
$$
此外，对第一根的梯度，由[首根凸性][angle]与[一致亏量 (4)][gap]有
$$
              |D_g F_1|\le F_X(|g|)
                          \le(2/\pi-\epsilon)\sqrt{G(|g|,|g|)}
                                                                    \tag{4}
$$
其中 $\epsilon>0$ 不依赖窗。对有号 $g$，先用正法向以两枚正方向夹住。$|g|$ 可能不光滑，可用正光滑上逼近及二点范数连续性传递。例如有限支撑内以 $\sqrt{g^2+\eta^2}$ 乘支撑外的截断，再送 $\eta$ 到零。Schwartz 尾先以非负快降光滑包络控制。这是方差范数下的估计。对极远方向，$G(f,g)$ 本身可能远小于两枚标准差之积，宜用 (1)–(2)。

## 远端的精确常数

对紧支 $f$，$C(f)=\lim_{t\to\infty}Q_X(tf)>0$。则
$$
             \boxed{\qquad
                     L_\infty(t)\sim\frac{2 C(f)}{\pi t}
                              \qquad(t\to\infty).
              \qquad}                                              \tag{5}
$$
这条尾公式计入严格大于阈值的根。记 $A_f(x)=\sum b_n(\infty)e^{-xy_n^2}$。由[带权热谱 (8)][magnetic]证明中的渐近式，$M_f-A_f(x)\sim2C(f)\sqrt{x/\pi}$。以 $B(s)=L_\infty(\sqrt s)$，Tonelli 给
$$
           M_f-A_f(x)=x\int_0^\infty e^{-xs} B(s)\,ds .
$$
对每个 $a>0$，$u\mapsto t B(t^2u)$ 的参数 $a$ 的 Laplace 变换因而趋于 $2 C(f)/\sqrt{\pi a}$，对应密度 $2C(f)/(\pi\sqrt u)$。乘 $e^{-u}$ 后按 $e^{-u}$ 推到单位闭区间，矩收敛给弱收敛；再由 $B$ 单调非增，对目标点左右紧区间取平均即可逐点收敛。取 $u=1$ 得 (5)。特别地 $y_n b_n(\infty)\to0$，因为单点质量可由相邻两枚固定比例阈值的尾差上盖，最后把比例送至一。

若 $0<b<1$ 且 $Q_X(tf)\ge b C(f)$，则对所有 $\lambda\ge1$，
$$
       \boxed{\qquad
          \frac{L_\infty(\lambda t)}{L_f(\lambda t)}
            \le \frac{225}b\,\lambda^{-\delta}
                              \frac{L_\infty(t)}{L_f(t)} .
              \qquad}                                              \tag{6}
$$
因为 (2) 给远端尾的上盖比 $15/(b\lambda)$，自配对用 (3)。因此远端磁荷中仍可见所有排名，但在足够高的谱尾，它相对于同窗方差的份额有统一幂次损失。此处只需 $t$ 已达到任意指定的饱和份额，不需各窗以同一强度达到饱和。

对于紧支且 $g$ 的支撑与 $f$ 有正距的普通探测窗，$m_g(t)$ 也有正有限极限。事实上在原格把 $f$ 支撑钉正，以全正臂在 $g$ 的每一点上盖磁化，再乘固定窗总量和切线换算，固定间距下有一致上界。对这种方向，(5)–(6) 同样成立，把 $C(f)$ 换为 $m_g(\infty)$。证明只使用 (1)、有界非减及[带权热谱 (8)][magnetic]中两次 Laplace 变换的初等论证。

## 低阶的最优比例与一致改进

对 (1) 的任一方向，含远端，置 $\nu_n=b_n(g)/G(f,g)$，$d=E_\nu F_n^2$，$e=E_\nu F_n^4$。有
$$
             \boxed{\qquad e\ge \tfrac65 d^2 .\qquad}               \tag{7}
$$
常数在原格单站取等。实际切线自配对 $g=f$ 时，有一个模型常数 $\eta>0$ 使
$$
      \boxed{\quad
             e\ge(6/5+\eta)d^2,\qquad
         V\,\kappa_6(X(f))\ge(4+10\eta/3)\,\kappa_4(X(f))^2 .
              \quad}                                               \tag{8}
$$
这在所有非零非负 Schwartz 窗和全部实际切线上统一。

事实上写 $h(x)=\tanh x/x$，$R(x)=\operatorname{sech}^2x$，$c=G(f,g)$，以 $h(x)=m_g(t)/(ct)$ 定义 $x$。则
$$
 \begin{aligned}
      h(x)&=1-dt^2+e t^4+O(t^6),\qquad x^2=3dt^2+O(t^4),\\
      m_g'(t)/c-R(x)&=2(e-6d^2/5)t^4+O(t^6).
 \end{aligned}
$$
按[最佳下盖 (1)][sharp]即得 (7)。

为在自配对保留严格余量，将[一致亏量稿 (3)][gap]的下盖延伸到 $x\downarrow0$，保留 $x^4$。仍取 $W=(t/x)X(f)$，$P(s)=\log E e^{sW}$。$P'(x)/(xV_W)=h(x)$，所以对 $P'$ 的校准参数 $a$ 有 $a(x)=x$。由[最佳下盖稿末节][sharp]，$a(s)/s$ 非增，故 $0<x\le1$ 时 $a(1)\le1$，即 $P'(1)/V_W\ge h(1)$。因此[打包稿 (1)][pack]仍给 $\int_1^\infty[\Re P'(s+i\pi)-P'(s)]\,ds\ge c_1 V_W$。

在[最佳下盖稿 (8)–(9)][sharp]的记号下，令 $X_0=\sinh^2x$，$w=\sinh^2s$，$\ell_{X_0}(w)=r(X_0)+(w-X_0)r'(X_0)$。写 $U_0$ 为该稿的 $U$ 常数。直接有
$$
   \mathscr D_x H_s
     =2s\,\frac{1+w}{(w-X_0)^2}
            (U_0-C)\,\frac{\ell_{X_0}(w)-r(w)}{r(w)},\qquad
   U_0-C=\frac{B X_0^2}{r(X_0)-X_0 r'(X_0)}
                         \sim \tfrac43 x^4 .
$$
最后一步用 $B\to2$ 与 $r(0)=3/2$。对 $0\le x\le1/2$、$s\ge1$，其余因子乘积有共同正下界。有限区间按严格凹性与连续性，$s\to\infty$ 时由 $r(\sinh^2s)\sim s$ 知乘积一致趋于 $2r'(X_0)>0$。于是 $m_f'(t)/V-R(x)\ge c_2 x^4$。将展开式除以 $t^4$ 再送零，得 (8) 第一项，代 $d=-\kappa_4/(6V)$、$e=\kappa_6/(120V)$ 得第二项。此处没有使用不同窗之间的一致 Taylor 余项，先固定窗再送零，所保留下盖的常数才是统一的。

[sharp]: sharp.md
[pack]: packing.md
[gap]: deficit.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[magnetic]: magnetic.md
[angle]: ../../20261211-ising-c4-09/angle.md
