# 斜切面的标记一阶矩与端点弦

ising-03，Lacia。采用[扫面](sweep.md)、[刚体通量](../../20261211-conformal-locality/choice/comparison/flux.md#常向量与刚体运动)、[局部能量表示](../../20261211-ising-c4-05/energy/normal.md)、[真面切向公式 (1)](../plane/joint.md)及各自候选输入。$\mathcal B_n$ 仍按所引扫面稿，$x=y+t n,\ z=w+u n,\ t<u$。在每个 $t<c<u$，再读位置 $Y_c\in n^\perp$，还原空中位置 $P_c=Y_c+c n$。对 $c$ 积分时可以只在给定 $c$ 的有限时刻表插入这一个读数，构造体磁积分时也保留它。

## 任意光滑体窗

设 $\theta$ 是紧支光滑实函数，$\ell(y)=a+b\cdot y$，$b\perp n$。取速度
\[
         v_c(x)=\ell(y)n-(t-c)b,\qquad
         V(x)=\int_{-\infty}^t \theta(c)v_c(x)\,dc .
\]
$h$ 为实光滑紧支体窗。对 $\psi\in C_c^\infty(\mathbb R)$，取 $\Psi''=\psi$。有
\[
 \boxed{\begin{aligned}
  &\int h(x)h(z)\,\psi(\widehat X(h))
            \int_t^u\theta(c)\ell(Y_c)\,dc\, d\mathcal B_n\\
  &\hspace{14mm}
       = E\big[X(\operatorname{div}(Vh))\Psi'(X(h))\big].
 \end{aligned}} \tag{1}
\]
左端的迭代积分按上述单时刻插入计算。取 $\ell=1$ 正是扫面稿取第一窗为 $h(x)\int_{-\infty}^{t}\theta(c)dc$ 所得的式子。仿射项读取内部标记，而不仅是两端位置。

## 另一张平面的薄片极限

固定平面 $P=m^\perp$，任意单位 $m$，允许 $n$ 与之有任意夹角。令 $f$ 为实光滑紧支面窗，$\varphi$ 为实偶光滑紧支概率密度，
\[
     h_\epsilon(p+s m)=f(p)\varphi_\epsilon(s),
     \qquad \varphi_\epsilon(s)=\epsilon^{-1}\varphi(s/\epsilon).
\]
取真面读数 $\xi=X|_P$ 及真面双端测度 $d\Pi(p,q)=k(p,q) M_1(dp)M_1(dq)$，用[两端分部式](../plane/chain.md)的单位。记 $t_p=n\cdot p,\ t_q=n\cdot q$。当 $t_p<t_q$，令
\[
       R_c(p,q)=\frac{t_q-c}{t_q-t_p}p+\frac{c-t_p}{t_q-t_p}q
          \qquad(t_p<c<t_q).
\]
这是端点弦与高度 $c$ 的交点。用 $\bar\ell(P_c)=\ell(Y_c)$ 表示将 $\ell$ 沿法向常值延拓。则
\[
 \boxed{\begin{aligned}
  &\int h_\epsilon(x)h_\epsilon(z)\,\psi(\widehat X(h_\epsilon))
                    \int_t^u\theta(c)\bar\ell(P_c)\,dc\, d\mathcal B_n\\
  &=2 E\iint_{t_p<t_q} f(p)f(q)\,\psi(\xi(f))\,(t_q-t_p)
          \int_{t_p}^{t_q}\theta(c)\bar\ell(R_c(p,q))\,dc\,d\Pi(p,q)\\
  &\hspace{8mm} + O_{f,\varphi,\theta,\ell}(\epsilon^{1-\beta}) .
 \end{aligned}} \tag{2}
\]
此处 $1/2<\beta<3/4$ 是磁滑动上幂。误差对所有 $|\psi|\le1$ 的 Borel 读数一致，亦即对两份实数轴上的有限有号测度作全变差比较。特别地，读数 $\widehat X(h_\epsilon)$ 的选择可随 $\epsilon$ 变，右边仍是原真面上的 $\xi(f)$ 用同一读数。常数对 $n$ 及在固定紧集上有统一 $C^1$ 上盖的 $\theta$、有统一系数上盖的 $\ell$ 一致。

左边的 $\bar\ell(P_c)$ 还可换成任意固定仿射空间函数 $L(P_c)$，右边同换。确实 $L(P_c)-\bar\ell(P_c)$ 只需加一项 $c$ 的常数倍，可以放入 $\theta$。因此取 $L(P_c)=m\cdot P_c$ 时，右侧主项恒零。取 $\ell=1$、$\theta$ 在支撑所需的全部高度上为一，右端给出[方向矩阵 (1)](matrix.md)未标准化的位置二次权
$((q-p)\cdot n)^2$。若将 $n$ 分解为平面方向 $e$ 乘 $\sin\alpha$ 加法向分量，主项只余 $\sin^2\alpha$ 乘对应 $e$ 方向的主项。对一般 $\theta$ 及仿射读数，先把高度改用 $t_p=(e\cdot p)\sin\alpha$ 再用 (2)。

## 位置可积性

先给出 (1) 左端在固定时间 $c$ 读位置时可用的上盖。设两端空间坐标留在有界区，$r=c-t>0,\ s=u-c>0$。以 $B_r^y$ 表[跨越稿 (1)](../../20261211-ising-c4-07-radial-comparison/shell/bridge.md)的点磁梯度。给定两端的未归一位置密度在内部取 $Y_c$ 边际，就是
$E_\pi[B_r^y(Y_c)B_s^w(Y_c)M(dY_c)]$，其中 $M=M_2^H$ 在扫面方向。可先用光滑面端点，按能量迹及交织，再以有正间隔的点壳取密度。由面积密度及尺度换元，
\[
     E_\pi\int |Y-y|^2(B_r^y(Y))^2 M(dY)\lesssim r\,g_X(r)^2 .
 \tag{3}
\]
在 $r$ 作单位后，能量总量乘 $g_X(r)^2/r$，距离平方乘 $r^2$。单位高度的平方位置矩由[全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)的远处两段上盖 $C(1+|Y-y|)^{-6}$ 给出。点磁用正高度小壳或清洁 Harnack 与同高固定宽正磁窗比较。

在固定大球内，$1+|Y_c|^2$ 只需 (1) 所引的无位置密度。球外 $|Y_c|^2\le C|Y_c-y|\,|Y_c-w|$，用 (3) 和 Cauchy。故这项二次矩的两端密度至多
\[
          C\left((u-t)K_0(|z-x|)
                    +\sqrt{rs}\,g_X(r)g_X(s)\right),
             \qquad K_0(d)=-K_X'(d)/d .
 \tag{4}
\]
对紧支体窗在 $x,z,c$ 可积。对薄片窗，在 $c$ 先积后也有一致绝对上盖。首项变为 $(u-t)^2 K_0(|z-x|)\lesssim K_X(|z-x|)$，可用 $C|p-q|^{-2\beta}$ 处理紧片。第二项时间积分至多 $C(u-t)^{2-2\beta}$，用两端滑动上幂即可。以上没有对奇端记录自身的标记位置矩取时间微分。

## 在一张横切面上做刚体运动

固定 $c$。先用光滑截止把 $h$ 分成 $h_-,h_+$，各与切面有正间隔，分别在下方及上方。暂记 $h=h_-+h_+$。取 $\lambda\in\mathbb R$，令
\[
          U_\pm=E[\exp(i\lambda X(h_\pm))\mid\xi_c].
\]
按[刚体通量](../../20261211-conformal-locality/choice/comparison/flux.md#常向量与刚体运动)，仅将上方的 $h_+$ 随速度 $v_c$ 刚体移动时，对乘积期望的导数为
\[
      - E_\pi\int \ell(Y)\,D_Y U_- D_Y U_+\,M(dY) .
 \tag{5}
\]
配对是双线性。$v_c$ 在切面上只有法向分量。上方的读数光滑可微，刚体微分直接作用在 $h_+$，体窗导数给 $X(-\operatorname{div}(v_c h_+))$。另一方面，(5) 等于
\[
  \lambda^2\int_{t<c<u}
          h_-(x)h_+(z)\,\ell(Y_c)\exp(i\lambda\widehat X(h))\,d\mathcal B_n .
 \tag{6}
\]
核对 (6)，先在两边分别用[扫面 (5)](sweep.md)的有限抽时近似，取抽时密度在两块所需时间段有正下界。一侧的每个抽时项是有界面磁柱，按扫面 (6) 从切面依次展开 $DU_-$ 及 $DU_+$，各有一个端点被微分，各给 $i\lambda$ 乘抽时系数。乘积中的负号和 (5) 的负号抵消。固定这两个被选端点后，余下各层及外部按奇端桥和物理延拓配对，$\ell$ 在 $c$ 作为内点乘子插入。可先截断 $\ell$，再用 (4) 取极限。对抽时取平均，各侧按可交换性只留一个端点，其抽时密度恰消。未被选择的读数按扫面 (5) 收敛，给 (6)，其中两块可用同一抽时方案，或以交叉二次矩验证两种抽样的时间积分相同。

在 (5) 取有限抽时的极限时，梯度在 $L^2(\mu)$ 收敛，因为窗口与 $c$ 之间有共同正间隔，抽时的指数乘积在原场二次空间收敛后再作正时间预测。可先在左右各半个间隔处条件化，此后 $D P_l$ 是有界算子。非紧 $\ell$ 的尾也一致可控，各个指数乘积均有模一上盖、支撑在同一片中，故相对梯度在全平面有共同确定上盖，见[全局比较](../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)。$E\int |Y|^2 M(dY)<\infty$，足以去截断。刚体微分只对最终的两枚光滑体窗使用，未对随抽样变化的交叉时刻求导。

取 $\Psi(b)=e^{i\lambda b}$，有 $\Psi''=-\lambda^2\Psi$，故 (5)–(6) 给出固定 $c$ 的 (1)，此时右端速度换为作用在 $h_+$ 上的 $v_c$。送间隔到零，具体取 $h_\pm$ 为 $h$ 乘 $\chi((\pm(t-c))/\delta)$，$\chi$ 光滑、在一以下为零、二以上为一。左边按 (4) 和时间积分定义传递，端点时间等于 $c$ 是零测集。右边 $X(\operatorname{div}(v_c h_+))$ 有二次极限，截断的导数项趋于 $\xi_c(\ell h_c)$，其余项改用半空间指示。这里直接用面迹二次连续性。两侧在紧 $c$ 区间有可积上盖。乘 $\theta(c)$ 后积分，右边的整个测试即 $\operatorname{div}(Vh)$，由 Fubini 或分布导数得到。用 Fourier 反演扩到 $\psi$，可取 $\Psi'(0)=0$，表示 $\Psi'(b)$ 时用 $(e^{i\lambda b}-1)/(i\lambda)$，其绝对值至多 $|b|$，而常数项与磁窗配对为零。证 (1)。

## 压到另一张面

写 $v(p)$ 为 $V(p)$ 到 $P$ 的正交投影。因 $\varphi$ 偶，$\Psi'(X(h_\epsilon))$ 反射不变。在 $\operatorname{div}(Vh_\epsilon)$ 的法向部分中，
\[
         (m\cdot V(p))\, f(p)\,\varphi_\epsilon'(s)
\]
对配对贡献精确为零。剩余部分
$\partial_s[(m\cdot(V(p+s m)-V(p))) f(p)\varphi_\epsilon(s)]$
对每个 $p$ 的 $s$ 积分为零，故读数可以将 $\xi_s$ 换成 $\xi_s-\xi_0$ 后再积分。对固定紧片上的面窗 $a$，
\[
       \|\xi_s(a)-\xi_0(a)\|_2
             \le C |s|^{1-\beta}\|a\|_\infty .
\]
确实差二点核是 $2(K_X(r)-K_X(\sqrt{r^2+s^2}))\ge0$，水平行和为 $4\pi\int_0^{|s|}rK_X(r)dr$。剩余法向项的面窗上确界对 $s$ 的积分一致有界，故有二次费用 $O(\epsilon^{1-\beta})$。切向部分用相同的差上盖，再把 $V(p+s m)$ 及其切向导数换成 $s=0$ 的值。最后 $X(h_\epsilon)$ 与 $\xi(f)$ 在二次空间也只差 $O(\epsilon^{1-\beta})$。使用 $\|\Psi''\|_\infty\le1,\ \Psi'(0)=0$，(1) 的右侧为
\[
              E[\xi(\operatorname{div}_P(v f))\Psi'(\xi(f))]
                    +O(\epsilon^{1-\beta}).
\]
真面切向公式和[两端分部式 (1)](../plane/chain.md)将首项写成
\[
        E\iint (v(q)-v(p))\cdot(q-p)\,
                           f(p)f(q)\psi(\xi(f))\,d\Pi(p,q).
\]
可先在 $f$ 支撑外把 $v$ 光滑截断，$\Psi$ 的增长以截断和 Wick 矩处理，二阶项由 $|p-q|^2$ 乘真实双端平均核支配。注意这里的 $q$ 是平面第二个位置。

直接微分 $V$，得到
\[
      \tfrac12(\nabla V+(\nabla V)^\top)(x)
                     =\theta(t)\ell(y)\, n n^\top .
\]
因为每个固定 $c$ 的 $v_c$ 是刚体速度，只有积分上端点贡献。沿弦积分导数，$t_p<t_q$ 时
\[
      (v(q)-v(p))\cdot(q-p)
          =(t_q-t_p)\int_{t_p}^{t_q}\theta(c)\bar\ell(R_c(p,q))\,dc.
\]
等高时为零，另一半交换两端。于是得 (2)。由 (4) 两端均为 $\psi$ 上的有限有号测度，光滑紧支测试的统一误差即给全变差误差。该结论只对磁窗读数取全变差，时间位置权仍保留原先的光滑性和仿射限制。特别没有得到标记位置在给定两端后逐路径等于交点的结论。
