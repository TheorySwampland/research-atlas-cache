# 逐切线、单个截面导数和固定输出质量窗

## 1　与加权结果分开

采用[全纯缺陷 (2)–(4)](rgplus.md)、[质量相位 (2)–(3)](currenttransport.md)、[整锥 (1)](boostcone.md)、[截锥导数第 2 节](conerate.md)、02 [真长度的有限传播][prop]和 t16w [单切线 (1)][single]的候选前提。以下不取磁加权，不预设全锥期望有限。质量、长度指同一增广网上的内部算子 $M,\Lambda$，$H=M^2,\ Q=\Lambda^2$，共用单位 $K_X(1)=1$。本页 $J=J_X$，磁谱为实际 $d\rho_X$。$\Phi=J1$ 在 $M$ 图的对偶中定义，因为 $\int(1+m^2)^{-1}d\rho_X(m)<\infty$。

**候选定理。** 若某条实际切线 $X$ 及某个有限 $R_*$ 有 $k_X^+(R_*)>0$，则对任意预定的正开段，存在固定的紧正质量带 $I\Subset(0,\infty)$ 及单位波 $\psi=\mathbf1_I(M)\psi$，使
$$
   F(s)=\lim_{\epsilon\downarrow0}
        \left\langle \psi,\,
           M e^{iQ/(2s)}e^{(i-\epsilon)sH/2}\Phi\right\rangle ,
                  \qquad s>0                                       \tag{1}
$$
局部一致存在，并且在预定段的某个内开段上有严格正的模下界。$\psi$ 与 $s,\epsilon$ 均无关。切线 $X$ 可以是[全纯缺陷稿 (1)](rgplus.md)所选的那一条。

取 $T$ 遍历全部充分大的正实数，记 $W=\sigma_{-\log(2T)/2}X$。得到单个截面导数的下界
$$
 \boxed{\qquad
    (k_W^+)'(T)\ge
          \frac{c_X}{T n_X(1/(2T))}
            \ge c'_X T^{-1-\delta_+},\qquad
    n_X(\epsilon)=\sqrt\epsilon K_X(\sqrt\epsilon).
       \qquad}                                                      \tag{2}
$$
在 $W$ 固定后求导，再沿指定的尺度线读数。前稿在一整段上作积分或几何平均。这里无需对截面或切线作任何平均，且正信号可在真质量输出中只取 $X$ 单位的一个紧正带，在 $W$ 单位即 $(2T)^{-1/2} I$。没有先把输出压回单磁。若 C 失败，[质量输运第 6 节](currenttransport.md)给所需的 $X$，因而 (2) 在该假设下必有见证。

## 2　实边界先让正质量测试稠密

取 $v\in\operatorname{Dom}H$，使
$$
            H v\in\operatorname{Dom} M\cap\operatorname{Dom}\Lambda .
$$
内积右线性。对这样的一枚 $v$，令
$$
        F_v(s)=\left\langle e^{-iQ/(2s)}Hv,\,e^{isH/2}\Phi\right\rangle .
$$
这是 (1) 取未归一 $\psi=Mv$ 的值。由相位共轭，$e^{-iQ/(2s)}$ 把 $M,\Lambda$ 的共同图连续送到 $M$ 图上，范数在正参数内紧区有界。强连续性也成立，因普通范数连续，$M$ 图范数平方由二次多项式连续，弱图极限由闭性确定。右槽正规化在图对偶中局部一致收敛，直接在磁谱上用支配收敛即可。因此 $F_v$ 连续，而且共用内紧区上的一致误差只付 $H v$ 的共同图范数。

现在特别取
$$
  v\in\bigcap_{j\ge1}\operatorname{Dom}M^j,\qquad
                          \mathbf1_{\Lambda\le b}v=v
$$
的有限长度波。有限传播给 $Hv$ 也在同一长度带，用余弦二阶差商即可。要用正质量窗逼近 $v$，取实偶光滑紧窗 $\chi$ 在零附近为一，令
$$
        v_n=(\chi(M/n)-\chi(nM))v .
$$
则 $Hv_n\to Hv$ 于上述共同图。质量部分由谱定理。对长度部分，余弦传播给
$$
      \|[\Lambda,\cos(tM)]\|\le C|t|,\qquad
      \|[\Lambda,\chi(rM)]\|\le C_\chi r .
$$
第一式把长度按 $|t|$ 分段，余弦只连本段和相邻至多两段，先将长度取段左端再加段内有界误差。第二式用 Fourier 积分。高端在 $Hv$ 上直接应用。低端写成 $H\chi(nM)v=n^{-2}\widetilde\chi(nM)v$，$\widetilde\chi(r)=r^2\chi(r)$，由同一对易式长度代价趋零。

对任意此类 $v_n$，若 $Hv_n$ 只有质量紧支，$F_{v_n}$ 未必能直接延拓过整个上半平面。下面先取**有限长度**测试的延拓，最后再解决单一质量窗的选取。

## 3　若有限长度读数消失，虚时给零能调和

有限长度测试的 $F_v$ 在上半平面全纯，延拓为
$$
      \left\langle Hv,\ e^{iQ/(2z)} e^{izH/2}\Phi\right\rangle ,
                    \qquad \Im z>0 ,
$$
其中第一个指数只作用在 $\Lambda\le b$ 上。连续取正实边界由这段上指数乘子的共同图收敛及右槽图对偶收敛给出。对前者可在稍大长度段光滑截断，使用[质量输运稿 (3) 后](currenttransport.md)的图乘子界。

若每个有限长度 $v$ 的读数都恒为零，则在正实小段 Schwarz 反射，得到对每个 $\tau>0$，
$$
     \left\langle Hv,\ e^{Q/(2\tau)} w_\tau\right\rangle=0,\qquad
                 w_\tau=J e^{-\tau m^2/2} .                        \tag{3}
$$
这是局部的零能方程，正指数不要求在全空间定义。式 (3) 等价于用 $M$ 型测试：在有限长度段多留缓冲后截断正指数，$v$ 只需有有限长度、在 $M$ 的图内。确实，用紧时间光滑偶核平均 $\cos(tM)v$ 可取得所有质量幂的域，并在 $M$ 图收敛，有限传播保证长度段只小量增大。被测波在局部 $M$ 图内，正指数用带缓冲的光滑长度乘子即可。不同截断之间因正距支撑的 $H$ 型配对为零而相容。

设 $C=i[H,Q]$，在上述共同图上取型。相位共轭的两槽极化为
$$
  H(e^{itQ}u,e^{itQ}w)=H(u,w)+t C(u,w)+4t^2 Q(u,w).
$$
在两槽均有限长度时，左槽将 $t$ 换为 $\bar t$ 后该式对复参数也成立，由局部图乘子界及全纯延拓。于是 (3) 取 $v=e^{-Q/(2\tau)}u$，得
$$
          H(u,w_\tau)-\frac{i}{2\tau} C(u,w_\tau)
                                -\frac1{\tau^2} Q(u,w_\tau)=0 .     \tag{4}
$$
先对有限长度 $u$，右槽加带缓冲长度截断，复参数取 $-i/(2\tau)$。再将右槽截断送无穷。$w_\tau$ 在共同图内，缩放光滑截断在共同图收敛，这由质量型乘窗界和紧支稠密性给出，也可直接用二重交换子的分割式。具体取 $\chi_b(\Lambda)$ 在 $\Lambda\le b$ 为一、$\Lambda\ge2b$ 为零，导数 $O(1/b)$，则
$$
 H[(1-\chi_b)w_\tau]=
   \Re\langle(1-\chi_b)^2w_\tau,H w_\tau\rangle+
            \|\chi_b' w_\tau\|^2\longrightarrow0 .
$$
同样可用 $u=w_\sigma$。将 (4) 乘 $\tau$，和交换 $\sigma,\tau$ 后乘 $\sigma$ 再共轭的式子相加，联络项完全消去，得
$$
       Q(w_\sigma,w_\tau)=\sigma\tau H(w_\sigma,w_\tau) .
$$
即真实长度型在任意两枚实磁 Gaussian 上等于参考质量导数配对。由两槽全纯性扩展到 $\Re\sigma,\Re\tau>0$。按 t16w [单切线公式 (1)][single]及[整锥第 2 节](boostcone.md)，所有 $P_y(X)=0$，故 $k_X^+(R)=-h(X)/(8R)$，矛盾。

## 4　从有限长度检出转到固定紧正质量带

由第 3 节存在有限长度 $v$，其 $F_v$ 不恒零。它在正实轴的零集测度为零。可在任意内含的实段取上半圆，用 $\log|F_v|$ 的调和上盖及有界连续边值证明，若实零集有正测度便在内点得负无穷。第 2 节给 $F_{v_n}\to F_v$ 于任何内紧段一致，故存在一枚紧正质量测试 $v_n$ 的读数在某个实开段严格非零。

这里对任何预定正开段都能这样选一枚，允许紧正质量带依赖所选开段。没有把有限长度测试的复延拓移给真质量截断。

## 5　截面无需平均

在[全纯稿 (3)](rgplus.md)取 $y=2T$，$\epsilon=1/y$，则
$M_W=\sqrt\epsilon M$，$Q_W=Q/\epsilon$，$\Phi_W=\Phi/\sqrt{n_X(\epsilon)}$。在其 $x$ 直积分上展开 $H_W=2M_W^2/x$ 和长度型 $xQ_W/2$ 的平方，并按[相位共轭 (2)](currenttransport.md)把交叉项合回去，得到
$$
 \begin{split}
   2y^2 (k_W^+)'(y/2)-1
     = \frac{2y}{n_X(\epsilon)}
       \int_0^\infty
          \left\|M e^{ixQ/2}e^{(i-\epsilon)H/(2x)}\Phi\right\|^2
                 \frac{d\omega(x)}x,\qquad
      d\omega(x)=\sqrt{\pi/x}\,e^{-x/4}dx .
 \end{split}                                                        \tag{5}
$$
具体地每档待展开的型是 $y^2 H_W+y i[H_W,xQ_W/2]+4(xQ_W/2)$，故相位参数为 $1/y$。这一步没有用质量侧的角分析。

在 (1) 中取 $s=1/x$，任选一个严格内含于检出段的闭段，正则化后的配对在该段对所有充分小 $\epsilon$ 仍有正的模下界。故 (5) 右侧即使在该段只读 $\psi$ 分量，仍至少是 $c y/n_X(\epsilon)$。这证明 (2)。

**缺口。** 若能在每个实际 $X$、每个上述紧正质量测试上证明 (1) 的弱读数沿一列正则化趋零，哪怕只在同一非空开段上成立，也足够 C。此时先在实段通过第 2 节转给有限长度测试，再由第 3 节排除任何严格正的有限截面。现有有限传播用于截断和域控制，尚未给出该弱极限取零。这里的输出质量带不同于[加权补偿能量 (2)](coneuppersecond.md)的输入质量窗。

## 6　单截面导数的统一版

式 (2) 的常数和起点可在 $k_X^+(R_*)\ge c_*>0$ 上统一。这一加强针对完整输出，不要求第 4 节的紧正质量窗和 $\psi$ 也可统一。另有下面的更一般形式。令
$$
    J_W(T)=8T^2(k_W^+)'(T)-1,\qquad Z=\sigma_{\frac12\log(2T)}W .
$$
若 $|P_0(\sigma_t Z)|\ge c_0$ 对某个 $|t|\le D$ 成立，则有只依赖 $D,c_0$ 及统一输入的常数，对所有充分大的 $T$，
$$
   \boxed{\qquad J_W(T)\ge c\, T\sqrt{2T}\,K_W(\sqrt{2T}).\qquad}   \tag{6}
$$
从而[几何平均 (1)–(2)](rgpluslog.md)的左边可直接用 $J_W(T)$，包括紧不变集无固定点时的**每个相位、每个充分大截面**，以及遍历概率的密度一结论。只需照用该稿第 3–4 节选取 $t$。

证明两种统一性。若存在反例序列，则置 $X=Z,\ \epsilon=1/(2T)$，在变化的切线上，式 (5) 的积分趋零。这里 $n_X(\epsilon)^{-1}=\sqrt{2T} K_W(\sqrt{2T})$。在内紧段上换元为 $s=1/x$。取任一共同有限长度 $b$，允许 $v$ 随切线变化，$\Lambda\le b$ 且 $\|v\|+\|Mv\|\le1$。取更大的紧支长度窗 $\chi$，在 $[0,b+1]$ 为一，考虑
$$
     f_v(z)=H\left(v,\chi(\Lambda)e^{iQ/(2z)}e^{izH/2}\Phi\right),
                   \qquad \Im z>0 .
$$
这是型配对。不需要 $Hv$ 的普通范数。沿 $z=s(1+i\epsilon)$，与
$H(v,e^{iQ/(2s)}e^{(i-\epsilon)sH/2}\Phi)$ 的差至多为
$$
    C_b\epsilon
      \left(\|M e^{iQ/(2s)} e^{(i-\epsilon)sH/2}\Phi\|
                   +\|e^{(i-\epsilon)sH/2}\Phi\|\right)
$$
于任意固定正内紧段。确实两份型中都可插入 $\chi$，由长度局域性。两指数相除后减一再乘 $\chi$，上确界和长度一阶导数均为 $O_b(\epsilon)$，用图乘子界。末项普通范数为 $O(\epsilon^{-\delta_+/2})$。因此该斜段上的 $f_v$ 平方积分趋零，一致于上述 $v$。

在远离零的上半平面闭半盘上，$|f_v(z)|\lesssim_b 1+(\Im z)^{-(1+\delta_+)/2}$，由磁质量热积分和长度紧支乘子。将直径略旋至上述斜段，在旋转半盘上按[全纯稿第 4 节](rgplus.md)用对数调和上盖，直径部分按 Jensen 趋负无穷，弧端对数奇性可积且一致。再由正规族延拓，得 $f_v(i\tau)\to0$ 于任意正内紧 $\tau$ 段，一致于上述 $v$。

因此 (4) 在序列极限中成立。具体先取
$u=\chi_b(\Lambda) w_\sigma$，测试 $v=e^{-Q/(2\tau)}u$，其质量图范数一致有界。对固定 $b$ 送序列极限，再送 $b\to\infty$。后一步的图误差一致，因[复 Gaussian 图 (3)](anglegap.md)给 $\|Qw_\tau\|$ 上盖，第 3 节末式中的 $\|H w_\tau\|$ 也一致有界。由极化的消去得
$$
         Q(w_\sigma,w_\tau)-\sigma\tau H(w_\sigma,w_\tau)\to0
$$
于正参数内紧片。复参数上同样局部一致，由同一复图上盖及正规族逐变量延拓。按[单切线积分 (1)][single]或[截锥导数稿第 2 节](conerate.md)的 $x$ 分解，得到 $P_y(X)\to0$ 对任意固定 $y$。$x$ 的端部去除一致由复图界、磁滑动及 $d\omega$。同样得到 $P_0(\sigma_t X)\to0$ 对 $|t|\le D$ 一致，因为这只把 Gaussian 参数乘有界正倍率并换磁单位。第一种统一性取 $y=2R_*$ 即矛盾，第二种由移动中点矛盾，证明 (6)。

[prop]: ../../20261211-ising-c4-02-entropy/loss/threshold.md
[single]: ../../20261211-conformal-locality/light/single.md
