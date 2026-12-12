# 一个包络端点就能固定带一条无穷远腿的四点量

沿用[高斯磁荷定标](envelope.md)的 $\psi,\mathcal A,q_0$、偏序及其输入。下面只要求一个方向的极值。不调用反演。另用[单独送远的磁腿](../thermal/far-leg.md)、[热秩一](../thermal/rank.md)、[归一热响应](../thermal/charge.md)。均为待复核推导。

**候选结论。** 若 $\mathcal A$ 中存在共同最大点，或存在共同最小点，则全体 $Z\in\mathcal A$ 的以下三项各自相同，
$$
 \begin{aligned}
       K_Z(x,y)&=E[Z(x)Z(y)]=A|x-y|^{-2\Delta},\\
       B_Z(f,g,h)&=D^3 Q_Z(0)[f,g,h],\\
       A_Z(f,g)&=\Lambda_Z(Z(f)Z(g)).
 \end{aligned}                                                        \tag{1}
$$
这里固定同一个非负径向光滑紧支概率窗 $\phi$，以 $A_Z(\phi,\phi)=1$ 定标热系数。$A_Z$ 的核为同一个 $C|x-y|^\xi$，$0<\xi<1$。$B_Z$ 是归一远端的一枚磁腿与其余三枚局部腿的连通量。没有因此断言四枚有限点的连通量相同。

## 共同二点

[接触稿 (3)–(5)](envelope.md)已经给任意两个场的远端二点比趋一，且所有 $S_s Z=s^\Delta Z(s\,\cdot)$ 共用同一指数。该稿 (4) 的误差对 $\mathcal A$ 一致，因为场单位在固定正紧集中，截断半径固定为 $r^{1/2}$，合并余项和所有局部范数一致。故对于任意 $Z,W$，将 (5) 用于 $S_{1/r}Z,S_{1/r}W$ 在距离 $r$ 的二点，得到 $K_Z(1)=K_W(1)$。伸缩和径向性给出 (1) 第一项。此步只要全族在 $\psi$ 的一次磁荷导数相同。

## 缩到一点的接触

取共同最大点 $X$，它被每个 $S_s$ 固定。任取 $Y\in\mathcal A$，令 $H=Q_X-Q_Y$。最小点版本反向作差。对任一 $x\in\mathbb R^3$ 和 $l>0$，记
$$
           h_{x,l}(z)=l^{\Delta-3}\psi((z-x)/l).
$$
由定标及共同单位，$Q_Z(h_{x,l})=q_0 l^\Delta$ 对任一 $Z$ 成立。因此 $H$ 在 $h_{x,l}$ 取零，对一切方向的二阶型半正定。

固定实光滑紧支 $g$，$x$ 与其支撑有正距。下面证明
$$
     \lim_{l\downarrow0}\frac{D^2 Q_Z(h_{x,l})[g,g]}{q_0 l^\Delta}
                          = B_Z(x,g,g).                             \tag{2}
$$
右边第一槽用单点密度。取 $W=e^{Z(h_{x,l})}/E e^{Z(h_{x,l})}$，$V=Z(g)$，$q=q_0l^\Delta$。记 $\mathcal L$ 为磁泛函。求商给
$$
         D^2 Q_Z(h_{x,l})[g,g]=
              \mathcal L(W V^2)-q E W V^2
                  -2D Q_Z(h_{x,l})[g] E W V.                        \tag{3}
$$
可先把 $\psi$ 光滑截到半径 $l^{-\delta}$，其中 $\delta>0$ 固定充分小。由 $S_l Z$ 属同一紧族，指数及其所有固定阶矩的尾误差小于 $l$ 的任意预定幂。作用局部磁泛函时同[接触稿 (4)](envelope.md)按壳求和，因 $g$ 固定均无损失。此时 $W$ 支在半径 $2l^{1-\delta}$ 的小盒，取 $\delta$ 使 $(1-\delta)(\Delta+\eta)>\Delta$，$\eta$ 为[有号投影 (2)](../higher/signed.md)的余幂。

把 $W$ 投影到以 $x$ 为中心、与 $g$ 支撑分开的固定小壳。其条件均值为
$$
                   1+q\,E[Z(x)\mid\text{壳}]+o(q)
$$
在上确界下成立。严格地说可全在格上做，$Z(x)$ 用格胞单位的单自旋，$q$ 用被截断权的格磁系数除以相应场乘子。固定 $l$ 取格极限，再送 $l$ 至零。因 $K_Z$ 是共同纯幂，格上余项在首个极限后的上盖是 $C l^{(1-\delta)(\Delta+\eta)}$。该替换同时保持普通期望及乘壳外 $V^j$ 后的远端磁荷，先与更远一枚磁点配对即可。误差在固定盒上由磁泛函一次范数控制。故
$$
 \begin{aligned}
     E W V&=q K_Z(x,g)+o(q),& E W V^2&=K_Z(g,g)+o(1),\\
     D Q_Z(h_{x,l})[g]&=\int g+o(1),&
     \mathcal L(W V^2)&=q\,\mathcal L(Z(x)V^2)+o(q).
 \end{aligned}
$$
代回 (3) 正是 (2)。单点混合槽也可由[有限钉稿 (4)](../../20261211-ising-kac-fold/extremal/point.md)的分离点极限及磨光得到。

## 一个零迹的正型

(2) 给每个 $x$ 上 $T_x=B_X(x,\cdot,\cdot)-B_Y(x,\cdot,\cdot)$ 在避开 $x$ 的实测试上半正定。固定一个非负光滑紧支 $f$，$T_f=\int f(x)T_x\,dx$ 在与 $f$ 支撑有正距的开集 $U$ 上仍半正定。令 $\phi_{\epsilon,y}$ 为质量一的磨光窗。由[有限钉稿 (3)](../../20261211-ising-kac-fold/extremal/point.md)的短点式，对任一非负 $b\in C_c^\infty(U)$，
$$
          \lim_{\epsilon\downarrow0}\int b(y)
                  T_f[\phi_{\epsilon,y},\phi_{\epsilon,y}]\,dy
                  =-2\int b(y)(K_X-K_Y)(f,y)\,dy=0 .
$$
对 $g\in C_c^\infty(U)$，用半正定型的 Cauchy–Schwarz，不妨取 $b\ge|g|$，得到
$$
      0\le T_f[g*\phi_\epsilon,g*\phi_\epsilon]
      \le \|g\|_1\!\int b(y)T_f[\phi_{\epsilon,y},\phi_{\epsilon,y}]\,dy
                         \longrightarrow0 .
$$
极化即得全部分离槽相等。核有局部可积包络，无碰撞附加量，故 $B_X=B_Y$。

## 抽出两磁点的热系数

对实光滑紧支 $f,g$ 设 $V_Z(f,g)=Z(f)Z(g)-K_Z(f,g)$，$\phi_r=\phi(\cdot-r e_1)$。定义
$$
 T_Z(f,g;r)=\mathcal L_Z\big(V_Z(f,g) Z(\phi_r)\big)
       = B_Z(f,g,\phi_r)+K_Z(f,\phi_r)\int g+K_Z(g,\phi_r)\int f .
$$
右端已与 $Z$ 无关。声称
$$
        A_Z(f,g)=\lim_{r\to\infty}
                     \frac{T_Z(f,g;r)}{T_Z(\phi,\phi;r)} .          \tag{4}
$$

用格分母 $R$，格胞磁乘子 $u_R$，$\mathcal L_Z$ 的格对应量为 $\ell/u_R$。由[单独送远的磁腿 (1)](../thermal/far-leg.md)，对 $\phi$ 两枚标记落在正质量且相互分离的两个子窗时，$T_Z(\phi,\phi;r)$ 的格对应量下盖于 $c u_R^2 q_R P(R,rR)\asymp P(R,rR)$。其余点组贡献非负。这里在每个固定大 $r$ 上先令 $R$ 趋于无穷，比较不需 $P(R,rR)$ 本身已有极限。

从格上的 $V_Z(f,g)$ 扣除 $V_Z(\phi,\phi)$ 乘二者格热系数之比。该比由[热响应 (2)](../thermal/charge.md)趋于 $A_Z(f,g)$。余项均值和热系数均为零，按[热秩一 (1)](../thermal/rank.md)投到半径 $rR/4$ 后，上确界至多 $C_{f,g} P(R,rR)r^{-\eta}$。另把 $\phi_r$ 的磁腿投到其中心半径 $rR/4$ 的壳，上确界至多 $C u_R g_{rR}$，外面取 $\ell/u_R$ 再花 $C/(u_R g_{rR})$。这给 (4) 比值的误差 $O_{f,g}(r^{-\eta})$。

最后用有尺度律的端点 $X$。在[热响应 (1)](../thermal/charge.md)中同时缩放各窗，改变远端参考窗只改变归一因子，由两端热秩一的比值极限。故 $A_X(f_s,g_s)=a(s)A_X(f,g)$，其中 $f_s(z)=s^{-3}f(z/s)$。正连续乘法性给 $a(s)=s^\xi$，[短距界 (5)](../thermal/charge.md)给 $0<\xi<1$。平移和旋转不变性给出 (1) 最后一项所称的幂核。

由[磁梯度的热次项 (1)](../thermal/read.md)还得到高斯基场及其伸缩平移族上的热荷一致。

若允许将定标改为一段强度的积分，[高阶接触](touch.md)只用一侧便能处理整场。原来的单强度定标仍保留以下缺口。

本页只把[双端判据](envelope.md)的一半传到共同磁二点、三阶磁荷和二阶热荷。要仅从这半个假设得到整场，还缺对更高阶的识别。原格的单侧极值假设本身也仍待证。
