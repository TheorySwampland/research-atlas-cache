# 平方根质量尺度上的图能量趋零

本端 ising-03，Lacia。2026-12-12 UTC。采用[窄横窗临界消项 (1)](critical.md)、[平方根质量上界 (1)–(4)](root.md)及两稿的候选上游。模型、实际磁切线与有限轨道中心窗同前。先推到一切线性横频，再用质量图乘子取回固定内部向量和调和波。

## 结论

采用平方根质量稿的记号，$D_p=\sqrt{1+M^2/p^2}$，$K=-2MS/(1+M^2)$。在每枚指定的实际切线上，对每个固定 $w\in\operatorname{Dom}M$、$f\in C_c^\infty(\mathbb R)$、$d>0$，
$$
 \boxed{\qquad
    \lim_{p\to\infty}
          \|\mathbf1_{\{M>d p^{3/2}\}}D_p G(f(x)e^{ipx})w\|=0 .
       \qquad}                                                       \tag{1}
$$
$G$ 在此读内部位置。允许 $f=1$。若 $f$ 支在离零紧段，允许将 $w$ 换成正长度的 $Z$，按原稿 $\mu(g)Z$ 的含义。这一版本也在 02 [全轨道平衡测度](../../20261211-ising-c4-02-entropy/balance/spin.md)上成立，总质量允许无穷。特别在该直积分上，$U_1=\mathscr R(1)N_1$，$N_p=G(1-e^{ipx})Z$，则对每个 $0<c<C<\infty,\ d>0$，
$$
 \boxed{\qquad
   \lim_{p\to\infty}
       p \|\mathbf1_{\{cp\le |K|\le Cp,\ M>d\sqrt p\}}U_1\|_{\mathcal V}^2
                                    =0 .
       \qquad}                                                       \tag{2}
$$
这里 $\mathcal V$ 取 $D_1$ 图范数。因此 $U_1$ 在该角带上按 $p$ 归一的 $M/\sqrt p$ 图谱全部向零集中。可将 $U_1$ 换成 $N_1$。结论未给 $\sqrt p$ 以下各幂带的消项，也没有对任意 $p$ 依赖的输入取得一致性。

## 从局部平均到任一横频

先在有限中心窗，记 $G_{\rm full}(f)=H_f/b$，$K_*=\sqrt{2ab}$，$z=\mathbf1_I(b)x$ 如窄横窗稿。固定 $\vartheta\in C_c^\infty(0,\infty)$ 与 $f\in C_c^\infty(\mathbb R)$，参数 $\alpha$ 限在 $0<\alpha_0\le\alpha\le\alpha_1<\infty$。写
$$
      \xi_{p,\alpha}=
               \sqrt p\,\vartheta(a/p^3) H_{f(y)e^{i\alpha p y}} x .
$$
先有
$$
         \int_{\alpha_0}^{\alpha_1}
                  \|\mathbf1_I(b)\xi_{p,\alpha}\|^2d\alpha\to0 .
                                                                    \tag{3}
$$
取光滑实紧支 $\psi$，使 $\widehat\psi(\alpha)=\int e^{-i\alpha u}\psi(u)du$ 在该区间离零，支撑充分靠近零的概率窗即可。将剖面换成
$$
    p\int f(c)e^{i\alpha p c}\psi(p(y-c))dc
             =\widehat\psi(\alpha) f(y)e^{i\alpha p y}+O_f(p^{-1}),
$$
在全轴一致。余项在 $\xi$ 中为 $O_f(p^{-1/2})$，因为 $x\in\operatorname{Dom}b$。对替换后的向量关于 $\alpha$ 作全轴 Plancherel，平方积分等于
$$
    2\pi\int |f(c)|^2
        \|\mathbf1_I(b)p\,\vartheta(a/p^3)H_{\psi(p(\,\cdot-c))}x\|^2dc ,
$$
由[窄横窗稿 (1)](critical.md#结论)趋零。这证明 (3)。

其次，按该稿的 $V_\delta,W_\delta,R_x,Z_N,\ \delta=p^{-3}$，有
$$
   \alpha^{-2}\xi_{p,\alpha}
               =-p^{1/4} R_x W_\delta(f e^{i\alpha p y})+o(1)
                                                                    \tag{4}
$$
在 Hilbert 范数下对 $\alpha$ 一致，尚未投 $b$。取 $F=p^{-2} f e^{i\alpha p y}$，则 $\xi_{p,\alpha}=p^{1/4}V_\delta(F)$。由 08 [壳稿 (1)、(7)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)，$\|\xi_{p,\alpha}\|\lesssim1$。在[窄横窗稿 (3)](critical.md#以移频差表示壳)代入
$$
         F''=e^{i\alpha p y}
                         (-\alpha^2 f+2i\alpha f'/p+f''/p^2).
$$
先用 $\|p^{1/4}W_\delta(g)\|\lesssim p\|g\|_2$，得
$\|p^{1/4}R_x W_\delta(f e^{i\alpha p y})\|\lesssim1$。将此界用于 $f'$，再代回即得 (4)，误差为 $O(p^{-1/2})$。所有横窗都已除以 $p^2$ 后使用法向分部，固定阶导数费用仅是 $p$ 的固定幂。

由 08 [壳稿 (3)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#真空波的一致平移模)，$l=p(\alpha'-\alpha)$ 时
$$
  \left\|(\alpha')^{-2}\xi_{p,\alpha'}
       -e^{ilZ_N}\alpha^{-2}\xi_{p,\alpha}\right\|
                 \le C_f\big(\sqrt{|\alpha'-\alpha|}+p^{-1/2}\big).
                                                                    \tag{5}
$$
确实 $p^{1/4}\delta^{1/4}\sqrt{|l|}=\sqrt{|\alpha'-\alpha|}$，另一项 $p^{1/4}\delta^{3/4}(1+|l|)=O(p^{-1})$。平移差证明对 $|l|<1$ 时可把真空差上盖的 $\sqrt{|l|}$ 改为一，负号同理。$f e^{i\alpha p y}$ 的二次范数及乘 $y$ 的二次范数一致。$e^{il Z_N}$ 在 $a$ 的所选壳上至多将 $\sqrt b$ 改变 $C|l|p^{-3/2}=o(1)$，由 $2ab=M^2+k^2$ 及 $k$ 平移。故对固定正紧带 $I'$ 略大于 $I$，有
$$
    \|\mathbf1_I(b)e^{ilZ_N}\xi_{p,\alpha}\|
                       \le\|\mathbf1_{I'}(b)\xi_{p,\alpha}\|
$$
于充分大的 $p$。在 (5) 右侧比较范数，按 $\alpha$ 在 $\alpha'$ 任一固定小邻域内平均，再用 (3) 于 $I'$，最后缩小邻域，得
$$
           \sup_{\alpha_0\le\alpha\le\alpha_1}
                   \|\mathbf1_I(b)\xi_{p,\alpha}\|\to0 .
                                                                    \tag{6}
$$

### 中心窗内的同一单位

还可在 (6) 取 $\alpha=\alpha(t)\in[\alpha_0,\alpha_1]$ 及 $f=f_t$，其中 $t\in[0,1]$ 为中心标签，$f_t$ 取值于固定紧支、在 $C^2$ 范数中全有界的光滑横窗族。这里结论逐一用于可测选择。为避免把 (6) 中的上确界移入平方积分，说明如下。

先取常数 $f$、$\alpha$ 为简单函数。取精度 $\epsilon$ 固定的有限网，把 $\alpha(t)$ 圆整为 $\alpha'(t)$。圆整后的投影范数由 (6) 对有限网相加，趋零。比较两份时用 (5) 的简单函数版本，$e^{ilZ_N}$ 逐片取 $l=p(\alpha-\alpha')$。该式的常数不增加片数因子。具体在 (4) 的有限窗证明中，横窗 $F$ 及其替代项的二阶导数上盖、固定阶多项式费用均逐片一致。按 08 壳稿 (7) 的证明，紧流恢复和局部能量图在整窗应用一次，推进不微分中心标记，真空估计则先在各片用累积质量上盖再对中心积分。对 (5) 的真空平移差，逐片用 $\min(1,\epsilon p/M)$ 的平方，及 $M<1$ 的指标，仍有同一递减上盖。高低带换位使用 $a,N$ 的固定交换子上盖和 $|l|\le\epsilon p$，每片的 $Z_N$ 图范数平方按相同的真空计算相加。因此 (5) 给全窗的代价 $O(\sqrt\epsilon+p^{-1/2})$。可先比较带 $I$ 和略大带 $I'$。送 $p$ 到无穷再送 $\epsilon$ 到零即可。

对任意可测 $\alpha$，固定 $p$ 后用简单函数一致逼近，在 $H_f$ 上只需对乘在 $b x$ 上的剖面取一致范数。最后对 $f_t$ 取固定有限网，由 08 壳稿 (7) 的二阶导数上盖控制逼近代价，先送 $p$ 再细化网。尤其适用于 $\alpha(t)=e^t,\ f_t(y)=f(e^t y)$。

## 质量图与逐切线

令 $g_{p,t}(y)=f(e^t y)e^{ip e^t y}$。对有限中心窗上带内任意固定 $w_0\in\operatorname{Dom}K_*$，有
$$
     \lim_{p\to\infty} p^{-1}
        \|\mathbf1_{\{K_*>d p^{3/2}\}} K_* G_{\rm full}(g_{p,t}) w_0\|
                         =0\qquad(d>0).
                                                                    \tag{7}
$$
先取 $w_0=z$。在 $d p^{3/2}<K_*<D p^{3/2}$ 的每个固定倍率段，换成 $a/p^3$ 的固定紧窗，(6) 即给 (7)。大端由 08 壳稿 (5)、(7) 用 $D^{-2/3}$ 控制，常数可依赖 $z$。一般 $w_0$ 取稠密族中固定 $z$ 作 Hilbert 逼近。由完整剖面的质量图界，
$$
 p^{-1}\|K_*G_{\rm full}(g_{p,t})(w_0-z)\|
    \le C_f\big(\|w_0-z\|+p^{-1}\|K_*(w_0-z)\|\big).
$$
在固定逼近下只取 $p\to\infty$，故 Hilbert 稠密已足够。

在指定切线 $X$ 上，将内部 $w$ 与固定正紧 $b$ 带、$|Y|\le\epsilon$ 的光滑外部单位波作张量，沿 02 [有限窗单位搬运](../../20261211-ising-c4-02-entropy/balance/ward.md#伸缩只在不同区间间使用)送到 $X_t$ 的单位。得到的固定截面在共同正紧 $b$ 带且属于 $K_*$ 域。把 (7) 的高带限制为 $M>d p^{3/2}$，改用 $D_p\le C K_*/p$。换元后质量为 $e^t M_X$，完整位置在 $g_{p,t}$ 内变为 $Y+x$。因此回到 $X$ 仍能限制在 $M_X>d p^{3/2}$，$D_p$ 改用 $M_X$ 定义。剥去单位相位 $e^{ipY}$ 后，以 $f(x)$ 代替 $f(Y+x)$ 的 $D_p$ 图误差至多 $C_f\epsilon\|D_p w\|$，因为差剖面的振幅及一次导数除以 $p$ 均为 $O_f(\epsilon)$。送 $p$ 再送 $\epsilon$ 即得 (1)。对 $f=1$，先乘一枚半径 $T$ 的光滑截断。在 $w\in\operatorname{Dom} M^2$ 时，对所去的实虚两份用[剖面平方型](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)，图平方的上极限至多 $C\langle w,\mu(|x|>T)w\rangle$，因为一次导数除以 $p$ 由该区域的指示控制，含 $M^2w$ 的项有 $p^{-2}$。一般 $w$ 用同一图乘子界及普通范数逼近即可。

取 $f$ 支在离零紧段。按[原质量逃逸稿 (7) 后的余弦差](escape.md#接触波的一致逼近)，可在 $D_p$ 图中将 $G(f e^{ip\,\cdot})Z_X$ 换成 $G(f e^{ip\,\cdot})J_t[H_0(lM)]$，$H_0$ 为零值一的偶 Schwartz 余弦窗，误差至多 $C_f l^{1/2}$，一致于 $p\ge2$。这里 $J_t$ 读真实剪切列。固定 $l$ 后是 (1) 所允许的内部输入，故得到调和波版本。由[一次可积包络](escape.md#无穷测度与纯角带)及共同的常数上盖，支配收敛得平衡测度的结论。

最后取 $f=1$ 于 $c\le|x|\le C$，仍紧支避零，由[平方根稿末节](root.md#角带与零权重)的图移频给 (2)。结合该稿 (4) 的一致矩，对充分小的每个 $\sigma>0$ 还得到
$$
          p\int_{cp\le|K|\le Cp}
                 (M/\sqrt p)^\sigma (1+M^2)\,d\|U_1\|^2\to0 .
$$
确实在 $M/\sqrt p\le\epsilon$ 上用总带上盖，在 $\epsilon<M/\sqrt p\le D$ 上用 (2)，大端由更高阶矩控制。

**范围。** (2) 没有自动传给 $E=U'_1-2M^2(1+M^2)^{-1}U_1$。实轴小量经当前的 Cauchy 步骤仍有对数损失。这里也没有排除 $M\to\infty$ 且 $M=o(\sqrt{|K|})$ 对应的零原子权重。
