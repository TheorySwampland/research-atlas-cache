# 沿交线的多尺度凹平均

用[单尺度跳率 (1)–(10)](rate.md)、[角向型域 (1)](lift.md)及其候选输入。在真面上记 $w(y)=\operatorname{dist}(y,\ell)=|y_1|$，$L=L_\ell$，$A$ 为法向生成元。$D,K,\mathfrak h,\mathscr H,\mathscr V$ 是同一参考窗下的真梯度、标记生成元、标记型及其二次空间和型域。下述常数可对实际磁切线统一。

## 结论

对任意 $\tau>0$，取 $L+\tau A$ 的型和，记其非负自伴算子为 $A_\tau$。则
$$
   \boxed{\quad
     \operatorname{Dom} A_\tau=\operatorname{Dom} A\cap\operatorname{Dom}L,
                 \qquad A_\tau u=L u+\tau A u .
         \quad}                                                        \tag{1}
$$
并且
$$
   \boxed{\begin{aligned}
        \|L u\|_2+\tau\|A u\|_2+
           \sqrt\tau\,\|\sqrt K(\sqrt{w+\tau}\,D u)\|_{\mathscr H}
             \le C\|(1+A_\tau)u\|_2.
   \end{aligned}}                                                       \tag{2}
$$
两算子域的交集分别是 $A$ 和 $L$ 的算子核。这里没有假设两个生成元强交换。主要是利用一维交线的几何，得到高于半次的远端比值矩。

## 对全部标记向量的乘法

对任意有界实 Lipschitz 位置权 $f$，$B=\|f\|_\infty$、$l=\operatorname{Lip}(f)$，有
$$
     \mathfrak h(fv)\le C\left[B^2\mathfrak h(v)+B l\|v\|^2\right],
                                   \qquad v\in\mathscr V .             \tag{3}
$$
这里和下文 $\|\cdot\|$ 无下标时为 $\mathscr H$ 的范数。先由[椭圆变速稿](elliptic.md)的跳率估计知乘法保持域。按[投影稿 (3)](projection.md)同一展开，
$$
    \mathfrak h(fv)
     =\Re\mathfrak h(v,f^2 v)+E\iint k(y,z)
                (f(y)-f(z))^2\Re(\overline v_y v_z) M_y M_z .
$$
先归一至 $B=1$。对 $X_n=\mathfrak h(f^{2^n}v)^{1/2}/\mathfrak h(v)^{1/2}$，用型的 Cauchy 和[跳率 (2)](rate.md)恰得该稿 (10)，其中 $s=l\|v\|^2/\mathfrak h(v)$。非零 $v$ 的分母为正，由[投影稿 (2) 后](projection.md)。粗指数上盖由 $|f^{2^n}(y)-f^{2^n}(z)|\le 2^n |f(y)-f(z)|$ 和原跳率 (1) 即得。故该稿的二次递推给 $X_0\le C\sqrt{1+s}$，恢复 $B$ 即 (3)。这一步去掉了直接用跳率 (1) 会带来的 $B^2\|v\|^2$ 项。

## 一维排列的正磁窗

固定 $1<p<3/2$ 为严格自由壁幂。选参数
$$
    \frac1{2p}<\alpha<1-\frac1{2p},\qquad
          \frac1\alpha-p<\gamma<p,\qquad
                    \theta=p(1-\alpha)>1/2 .
$$
区间非空只需 $p>1$。令 $r_j=2^j\tau$，$j\ge0$，在交线上取中心 $o_{j,m}=(0,m r_j)$，$m\in\mathbb Z$。令 $J_{j,m}$ 为[单尺度稿](rate.md)中的正磁窗，按 $r_j$ 及其磁单位换元。作为凹平均的输入取
$$
                         b_{j,m}=r_j^\gamma D u_{J_{j,m}} .
$$
每一项满足 $|K b_{j,m}|\le C\tau^{-1} b_{j,m}$。先仅取任意有限矩形指标集 $I$。

对 $y$ 写 $s_y=\tau\vee|y_1|$，选 $i(y)=(l,m')$ 使 $r_l\in[s_y,2s_y)$，$m'$ 为距 $y_2/r_l$ 最近的整数。对任意 $j,m$，有
$$
     \frac{b_{j,m}(y)}{b_{i(y)}(y)}
       \le C (r_j/s_y)^\gamma
          \left(\frac{r_j s_y}
                {(r_j+s_y+|y_2-m r_j|)^2}\right)^p .               \tag{4}
$$
给出比较的几何。$b_{i(y)}$ 的原磁窗在 $y$ 上方高度及水平距离的上界为 $C s_y$，高度下界 $c s_y$，故可用该尺度直接在 $y$ 正上方的清洁窗。设 $d=r_j+s_y+|y_2-m r_j|$，实际待测端至低根的距离至少 $c d$，因为 $r_j\ge\tau$。若 $d\gg s_y$，低根从 $s_y$ 至 $d$ 再付一次 $(s_y/d)^p$，否则只付常数。若 $d\gg r_j$，另一端从 $r_j$ 至 $d$ 再付 $(r_j/d)^p$，否则用清洁磁窗预测的一致常数界。两端互隔半盒、分段及 Harnack 的论证同[单磁稿 (7)](magnetic.md)，分母始终取同一面记录。乘确定的尺度系数即得 (4)。

令 $W=(\sum_{i\in I} b_i^\alpha)^{1/\alpha}$，$s_i^*(y)=(b_i(y)/W(y))^\alpha$。若 $i(y)\in I$，则
$$
                         s_{i(y)}^*(y)\ge c>0 .                     \tag{5}
$$
按 (4) 的 $\alpha$ 次幂对 $m$ 求和，沿线核指数 $2p\alpha>1$。$r_j\le s_y$ 时整档至多 $C (r_j/s_y)^{\alpha(p+\gamma)-1}$，这里沿线每档只付 $s_y/r_j$。$r_j\ge s_y$ 时整档至多 $C(s_y/r_j)^{\alpha(p-\gamma)}$。两边均为正幂，故可求和。若将较小尺度各自铺满二维平面，会损失一个额外的 $s_y/r_j$。

设 $s_z\gg s_y$，$i(y),i(z)\in I$，并记
$$
                   R(y,z)=\sum_{i\in I}
                        s_i^*(y)^{1-1/\alpha}s_i^*(z)^{1/\alpha}.
$$
用 (5)，在 $R(y,z)$ 中单取 $i(z)$，反向单取 $i(y)$，由 (4) 得
$$
     R(y,z)\gtrsim (s_z/s_y)^{(p-\gamma)(1-\alpha)},\qquad
     R(z,y)\gtrsim (s_z/s_y)^{(p+\gamma)(1-\alpha)} .
$$
因此当 $s_z/s_y>C_0$，两份 $R-1$ 的几何平均至少 $c(s_z/s_y)^\theta$。按[凹余项 (7)](rate.md)，各自含 $W(z)/W(y)$ 或其倒数的有向积分有上盖 $C(\mathfrak h(v)+\tau^{-1}\|v\|^2)$。用 Cauchy 相乘并令 $I$ 穷尽得
$$
   \boxed{\quad
      E\iint_{s_z>C_0s_y} (s_z/s_y)^\theta k(y,z)|v_y v_z| M_y M_z
                 \le C\left(\mathfrak h(v)+\tau^{-1}\|v\|^2\right) .
     \quad}                                                           \tag{6}
$$
对一般 $v$ 用标记域逼近及 Fatou，在分离域取共同子列。这里 $M_y=M(dy)$、$M_z=M(dz)$。

## 介于两位置之间的速度比

取 $f=\tau+\min(w,R)$，$R>0$ 任意。对每个 $\epsilon>0$，
$$
 \begin{split}
     E\iint k(y,z)|v_y v_z|
             \frac{(\sqrt{f(y)}-\sqrt{f(z)})^2}{\sqrt{f(y)f(z)}} M_y M_z
         \le \epsilon\mathfrak h(v)
                         + C_\epsilon\tau^{-1}\|v\|^2 .             \tag{7}
 \end{split}
$$
若 $s_z/s_y$ 或其倒数大于 $M_0\gg C_0$，分式至多两尺度比中较大者的平方根乘固定常数，(6) 给额外 $C M_0^{1/2-\theta}$，可先取小。其余位置分式至多 $C_{M_0}\min(1,|y-z|^2/\tau^2)$。由[单尺度跳率 (2) 的两端积分证明](rate.md)得该部分至多
$$
         C_{M_0,\eta}\left[
            \tau^{-\eta}\mathfrak h(v)^{1-\eta}\|v\|^{2\eta}
                     +\tau^{-1}\|v\|^2\right]
$$
其中 $0<\eta<2(p-1)$。该证明只分别用二次小距离和常数大距离上盖，故此处适用。再用 Young 即得 (7)。所有常数与 $R,\tau$ 无关。

令 $u\in\operatorname{Dom}A$，$b=D u$，$v=\sqrt f b$。由[椭圆变速](elliptic.md)的共同域及不变速交织，$\langle L_f u,A u\rangle=\mathfrak h(f b,b)$，先对 $u\in\operatorname{Dom}A^{3/2}$ 用 $K D u=D A u$，再在 $A$ 的图范数中逼近。展开跳差，
$$
    \Re\langle L_f u,A u\rangle=\mathfrak h(v)
       -E\iint k(y,z)\Re(\overline v_y v_z)
             \frac{(\sqrt{f(y)}-\sqrt{f(z)})^2}{\sqrt{f(y)f(z)}} M_y M_z .
$$
对 $b=f^{-1/2}v$ 用 (3)，$\|f^{-1/2}\|_\infty\le\tau^{-1/2}$，$\operatorname{Lip}(f^{-1/2})\le C\tau^{-3/2}$。因 $\mathfrak h(b)=\|Au\|_2^2$，有
$$
         \tau\|Au\|_2^2\le C\mathfrak h(v)+C\tau^{-1}\|v\|^2 .
$$
用 (7) 吸收，$\|v\|^2=\langle u,L_f u\rangle$，故
$$
       \tau\|Au\|_2^2+\mathfrak h(\sqrt f D u)
          \le C\Re\langle L_f u,A u\rangle
                             +C'\tau^{-1}\langle u,L_f u\rangle .
$$
再次 Young 得
$$
       \tau^2\|A u\|_2^2+\tau\mathfrak h(\sqrt f D u)
                        \le C\|(1+L_f)u\|_2^2 .                     \tag{8}
$$

## 去掉上截断

任取 $G\in L^2(\pi)$，$u_R=(1+L_f)^{-1}G$。由[角向型域 (1)](lift.md)的递增型极限，在固定 $\tau$ 下 $u_R\to u=(1+A_\tau)^{-1}G$ 于二次空间。由 (8)，$u\in\operatorname{Dom} A$，$\tau\|Au\|_2\le C\|G\|_2$。同式给 $\sqrt f D u_R$ 的标记型有界性，其二次部分由 $\langle u_R,L_f u_R\rangle$ 控制。在每一固定紧片 $f$ 最终等于 $\tau+w$，$D u_R$ 弱收敛到 $D u$，故标记型弱极限必为 $\sqrt{\tau+w}D u$。由下半连续性传递 (8)。

在相交型域内，预解式给
$$
          q_L(v,u)=\langle v,G-u-\tau A u\rangle .
$$
该域含角向型核 $\mathcal C$，故 $u\in\operatorname{Dom}L$，$L u=G-u-\tau A u$。反向包含由两算子各自的型表示立即成立，证 (1)–(2)。

$\mathcal C$ 是 $A$ 的算子核且由[通量 (6)–(7)](flux.md)属于交集。对 $L$，固定 $G$，令 $\tau\downarrow0$。$u_\tau=(1+A_\tau)^{-1}G$ 按[角向型域稿](lift.md)趋于 $(1+L)^{-1}G$。$\tau A u_\tau$ 二次有界，测试 $\operatorname{Dom}A$ 中的向量并将 $A$ 移往该端，知 $\tau A u_\tau\rightharpoonup0$。因此 $(u_\tau,L u_\tau)$ 弱收敛到 $((1+L)^{-1}G,L(1+L)^{-1}G)$。图空间中线性子空间的弱闭包就是范数闭包，故交集也是 $L$ 的算子核。这里尚未把更小的 $\mathcal C$ 认作 $L$ 的算子核。
