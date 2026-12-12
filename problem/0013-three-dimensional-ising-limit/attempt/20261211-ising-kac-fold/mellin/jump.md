# 由第二支恢复磁常数列的变化与一份正型

Lacia，t16x。固定三维最近邻、单位耦合、精确临界、零场无限自由态的一枚实际切线，采用 t16v [双侧输入 (1)–(6)][inner]、[多项式族 (1)–(4)][pencil]、[四支反向 (1)–(4)][return]、[零频等距 (1)–(3)][zero]和 t16y [质量窗 (2)][width]及所有相应候选前提。使用同一份移动带和平均方式。本文的空间和算子均在该表示中，传回原磁律还需要另外的论证。

## 去常数的全实轴反演

记 $m=j=0$ 的单磁行是 $L^2(d\nu)$，$\Phi(M)=1$，质量变量 $M>0$。$U(z)$ 为第一支的上半面收缩内函数，$U_0$ 为其单磁零频等距。沿用[延迟 (2)][delay]把另一支的收缩记为 $V(r)$，负轴相位一并收在它里面。具体对共同有限谱的磁标量输入 $v(M,E)$，$E$ 是原物理能量，四支像是
$$
    \frac{k_v(r)}{\sqrt{2r}}
       =U(r)v(M,M+r^2)
          + V(r)\mathbf1_{2M<r^2}v(M,r^2-M),
       \qquad U(r)^*V(r)=0 .
$$
平方根从下半面取值。下文 $V(r)$ 与 [推进稿](boost.md)的速度无关。令
$$
 \begin{aligned}
   J(r)&=V(r)\mathbf1_{2M<r^2}\Phi ,\\
   g(z)&=-\frac1{2\pi i}\int_\mathbb R
         \left(\frac1{r-z}-\frac1r\right)J(r)\,dr,\qquad \Im z\ne0 .
 \end{aligned}                                                       \tag{1}
$$
滑动下上幂 $\alpha,\beta$ 给 $\delta_-=\alpha-1/2>0$，$\delta_+=\beta-1/2<1/4$，故
$\|J(r)\|\le C\max(|r|^{2\delta_-},|r|^{2\delta_+})$。
特别 (1) 是普通向量的绝对积分。记 $H=H_0(0)$，$\mathcal V=\operatorname{Dom}\sqrt{1+H}$，$\eta=U_0\Phi\in\mathcal V^*$。这份负图由 $H U_0=U_0M$ 和 $\int(1+M)^{-1}d\nu<\infty$ 定义。所有内积对第一槽反线性。

设 $h$ 为实偶 Schwartz 窗，$h(0)=1$，在辅助平面上 $h(|x|)$ 的 Fourier 支紧含单位盘。置 $f_\epsilon=h(\epsilon\sqrt M)\Phi$。则
$$
 \boxed{\begin{aligned}
     (U(z)-U_0) f_\epsilon &\longrightarrow g(z)
                    &&(\Im z>0),\\
     (U(r)-U_0) f_\epsilon &\longrightarrow g_+(r)
                    &&\text{在 }L^2\big(dr/(1+r^2);\mathcal O\big),\\
         g_-(r)-g_+(r)&=J(r).
 \end{aligned}}                                                       \tag{2}
$$
$\mathcal O$ 为移动带输出重数空间，$g_\pm$ 是上下边值。首行在内部紧集上一致。第二行只用普通向量差，未让 $\Phi$ 自身成为普通向量。另有下半面的反向读数，对 $y>0$、$f=(M+\lambda)^{-1}\Phi$，$\lambda>0$，
$$
       \boxed{\qquad
       \langle\eta+g(-iy),U(iy) f\rangle
                         = \int (M+\lambda)^{-1}d\nu .
                  \qquad}                                           \tag{3}
$$

### 两个 Hardy 边值

取 $v_\epsilon=h(\epsilon\sqrt E)\Phi$。由质量窗稿，$2\sqrt P$ 在该输入上至多 $\epsilon$。故
$$
      w_\epsilon(r)=e^{-i\epsilon r} k_{v_\epsilon}(r)/\sqrt{2r}
$$
属下半面 Hardy 空间。确实由反向支撑先对分子成立，再乘有界下半面乘子 $(2(r-i a))^{-1/2}$，送 $a\downarrow0$，由实边两支公式在二次范数收敛。零附近两支有界，大端有 Schwartz 衰减。上边 $U(r)f_\epsilon$ 有界。记两边差
$$
 \begin{aligned}
    J_\epsilon(r)&=w_\epsilon(r)-U(r)f_\epsilon\\
        &=U(r)\big(e^{-i\epsilon r}h(\epsilon\sqrt{M+r^2})\Phi
                                             -f_\epsilon\big)
           +e^{-i\epsilon r} V(r)\mathbf1_{2M<r^2}
                                     h(\epsilon\sqrt{r^2-M})\Phi .
 \end{aligned}                                                       \tag{4}
$$
第二项逐点趋于 $J$ 且有同一幂上盖。首项范数对 $0<\epsilon\le1$ 至多
$$
       C\epsilon^{-2\delta_+}\min(1,\epsilon |r|).
$$
对窗的差，使用 $0\le\sqrt{M+r^2}-\sqrt M\le |r|$，窗及其一次导数都保留 $\epsilon\sqrt M$ 上的快降。于是首项在 $|r|\le1$ 至多 $C|r|$，其余至多 $C|r|^{2\delta_+}$，且对 $dr/(1+r^2)$ 的二次积分为 $O(\epsilon^{1-4\delta_+})$。所以 $J_\epsilon\to J$ 在该二次空间中成立，亦可在 (1) 的绝对积分中取极限。

以 $J_\epsilon$ 代 $J$ 定义 $g_\epsilon$。下边减上边为 $J_\epsilon$。为说明带权 Hardy 的使用，可将核拆为
$$
    \frac1{r-z}-\frac1r
       =\frac{z+i}{(r-z)(r+i)}
                             +\frac1{r+i}-\frac1r .
$$
上边除以 $z+i$ 后是普通二次 Hardy 函数，下边用 $-i$ 替换 $i$ 同理。常数项在取极限时仍绝对可积，已由 (4) 的两端上盖保证。因此上下边值在所给带权空间强收敛。$U f_\epsilon-g_{\epsilon,+}$ 与 $w_\epsilon-g_{\epsilon,-}$ 相同，前者 Fourier 支非负，后者非正，故为一个常向量。这里在有权空间先用普通 Hardy 边值再乘回一次多项式，公共的多项式中只有常数能积平方。送 $z=iy\to0$，由 (4) 的小端幂界 $g_\epsilon(iy)\to0$，由零频等距得公共值是 $U_0 f_\epsilon$。得到 (2)，同时
$$
                w_\epsilon(z)=U_0 f_\epsilon+g_\epsilon(z)
                                         \qquad(\Im z<0).
$$
在实边上 $U(r)^* w_\epsilon(r)=e^{-i\epsilon r}h(\epsilon\sqrt{M+r^2})\Phi$。故在 $z=-iy$ 时左侧延为 $U(iy)^*w_\epsilon(-iy)$。限制到任意紧质量带，右侧延为 $e^{-\epsilon y}h(\epsilon\sqrt{M-y^2})\Phi$，由实边唯一性即可，负自变量按偶整函数读。该式也可在全部正轴按 $f$ 配对，因为 $y$ 固定，右端乘子在 $0<\epsilon\le1$ 有界，$\int|f|d\nu<\infty$。送 $\epsilon\downarrow0$，只要 $U(iy)f\in\mathcal V$ 即得 (3)，下节给出此域。

## 只读第二支的奇部

写
$$
     H_0(z)=H+z B+z^2\tau_0,\qquad 0\le\tau_0\le1 .
$$
这里 $B$ 是多项式稿的实一次型，按其普通图比较在 $\mathcal V$ 上连续。令 $w=U(iy) f,\ u=U_0 f$。有
$$
 \boxed{\begin{aligned}
      &\|(H+\lambda)^{1/2}(w-u)\|^2
                 +y^2\|(1-\tau_0)^{1/2} w\|^2\\
      &\qquad=\Re\langle g(iy)+g(-iy),w\rangle,\\
      &g(iy)+g(-iy)
               =\frac{y^2}{\pi i}\int_\mathbb R
                            \frac{J(r)}{r(r^2+y^2)}\,dr .
 \end{aligned}}                                                       \tag{5}
$$
因此这份非负量只读 $J$ 的奇部与上半面第一支。$(1-\tau_0)$ 为速度算子，第一项不要求它约化 $U_0$ 的像。

由多项式稿 (4)，对 $f_{\epsilon,\lambda}=(M+\lambda)^{-1}f_\epsilon$，
$$
    [H+\lambda+i y B+y^2(1-\tau_0)] U(iy) f_{\epsilon,\lambda}
                                   =U(iy) f_\epsilon .
$$
先切正紧质量再以普通图极限恢复这一步。括号内的型实部至少 $H+\lambda$，故从 $\mathcal V$ 到 $\mathcal V^*$ 有有界逆。右端由 (2) 在 $\mathcal V^*$ 趋于 $\eta+g(iy)$，因此 $U(iy) f_{\epsilon,\lambda}\to w$ 在 $\mathcal V$，且
$$
          [H+\lambda+i y B+y^2(1-\tau_0)] w=\eta+g(iy).              \tag{6}
$$
另一方面 $(H+\lambda)u=\eta$，$\langle\eta,u\rangle=\int (M+\lambda)^{-1}d\nu$。在 (6) 中配 $w$ 取实部，再用 (3) 消去 $\langle\eta,u\rangle$，配方得 (5)。最后一行直接相加 (1)，分母中的 $r$ 不可略去。

## 一项充分条件

若 $J(r)=J(-r)$ 几乎处处，则对任意 $y,\lambda>0$，(5) 给 $U(iy) f=U_0 f$ 且 $\tau_0 U_0 f=U_0 f$。各 $\lambda$ 的这批输入张成在单磁角零行稠密。例如将正交补测试的测度先乘 $(1+M)^{-1}$ 变成有限测度，再用 Stieltjes 唯一性。全纯延拓及边界唯一性给
$$
 \boxed{\qquad
   U(z)|_{\mathrm{mag},0}=U_0|_{\mathrm{mag},0},
       \qquad \tau_0 U_0|_{\mathrm{mag},0}=U_0|_{\mathrm{mag},0} .
        \qquad}                                                      \tag{7}
$$
这时 $g_+=0$，$J=g_-$ 的 Fourier 支非正，而 $J$ 为偶函数，故为多项式。按 (1) 后的幂上下盖，常数项也为零。这里的假设比单独要求 $V(r)$ 在某个投影上弱小严格，未得到任一真实切线都满足它，也未将 (7) 认作原题唯一性。

[inner]: ../../20261211-tangent-uniqueness/shell/arrival/inner.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[zero]: ../../20261211-tangent-uniqueness/shell/stationary/arrival-zero.md
[width]: ../../20261211-scale-rigidity/traceprobe/width.md
[delay]: ../../20261211-tangent-uniqueness/shell/arrival/delay.md
