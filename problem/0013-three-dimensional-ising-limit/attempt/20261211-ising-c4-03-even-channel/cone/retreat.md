# 多项式代价可降到有界代价，代价是楔边略退

ising-max-03，Lacia。题定实际切线列。用[两楔制备 (1)](traceleg.md)（`c931adaf`）、[两个切口 (1)](budget.md)、[移动切口 (1)–(4)](slide.md)（`ede397ef`）、[热核递推 (1)–(5)](heatloop.md)、[切片热核 (1)–(3)](tailheat.md)（`bbcad96a`）、[纵位计数](depth.md)和[半侧提升 (1)–(4)](side.md)的候选前件。这里仍是一根轴上的真实二次荷，含两个中心以外的所有余量。

## 结论

设 $R_i\to_\omega\infty$，两个横中心间距同阶于 $R_i$，$V_i$ 是距中心集距离平方的真荷，$U_i=V_i/b_i$。在能量、纵推进和真 $V_i$ 谱紧空间 $\mathcal T_n$ 的总纵动量正紧带上，取两份额均正的波
$$
         z=e^{-V/2}\mathcal Z,\qquad
     \cos(t\sqrt{2ba})\mathcal Z=\mathcal Z,\qquad
          \|\mathbf1_{\sqrt U\le r}\mathcal Z\|\le C(1+r)^q,\quad q<3/2 .
$$
余弦按[内调和稿 (6)](twin.md)的有限传播配对。假设 $z_i$ 有[纵位稿 (1)](reach.md)的两份制备，那里取 $N_i=R_i^\nu,\ 0<\nu<2$。则对任意 $\alpha>\nu$ 和每个精度 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
       &\exists\ A_{\pm,i}\in
          \mathcal M_i\{\pm u<0,\quad \pm v>-R_i^\alpha\},\\
       &\sup_i\|A_{\pm,i}\|<\infty,\qquad
         \lim_\omega\|A_{\pm,i}\Omega_i-z_i\|<\epsilon .
 \end{aligned}}                                                     \tag{1}
$$
算子上盖可依赖 $\epsilon,\alpha$。未要求两侧是同一算子的两个 Tomita 腿。特别[固定截断稿 (3)](trace.md)的同一母波在[迹波制备稿](traceleg.md)选取后有 (1)，可取 $\alpha<1$。不推出未平移楔的支撑 $Pz=z$。

## 一侧支撑的约化

先证右侧。对实数 $\gamma>\nu$，$S_\gamma$ 为整个 Hilbert 超积上的投影，投到所有固定 $\nu<\gamma'<\gamma$ 时
$$
                A_i\in M_{R_i^{\gamma'},i}',\qquad
                \sup_i\|A_i\|<\infty
$$
的真空腿闭张成，$M_{T,i}$ 仍指 $u>0,\ v<-T$ 的左楔。各层嵌套。$S_\gamma$ 保留 $\mathcal T_n$，在其上约化 $a,b,V$ 和所有份额。

具体地，$[e^{is_i B_i}]$ 对任意有界参数列保留此支撑及其补，因平移余量只乘固定有界倍率，指数有余地。所以投影保推进谱紧。半群 $e^{-it a_i},e^{it b_i},e^{it V_i}$（$t\ge0$）均保持相应原楔真空腿及其算子上盖。最后一个由剖面非负和 $V_i$ 与 $b_i$ 对易。对其中任一非负生成元 $H_i$，以相应单侧光滑紧支概率窗 $\rho$ 平均这些酉，取
$$
          D_L=[\,\widehat\rho(H_i/L)\,].
$$
$D_L$ 保该支撑，因每一项是对同楔算子作有界弱积分；其像在 $H_i$ 谱紧部分，且在该部分上 $L\to\infty$ 时强趋恒等。在谱紧部分的正交补为零，因 $\widehat\rho$ 在无穷处消失。故谱紧投影保持原支撑，亦即与 $S_\gamma$ 对易。在该谱紧部分，单侧时间不变的闭空间对全群不变，因正能量矩阵元在半面全纯，实边在开半轴为零即恒零。故有约化性。物理能量谱紧等于 $a_i,b_i$ 同时紧；有限横窗的非负荷亦有同一单侧不变性和共同 $b$ 界。逐中心穷尽得份额结论。

## 把切口放在支撑跳变的连续点

若 (1) 右侧在某个 $\alpha$ 失败，取
$\nu<\gamma<\min(\alpha,2)$。则 $(1-S_\gamma)z\ne0$。下面选择满足两个额外条件的 $\gamma$。

第一，$\gamma$ 取在 $\gamma'\mapsto\|S_{\gamma'}z\|^2$ 的连续点。于是
$$
       x=(1-S_\gamma)z
          \ \perp\ \bigcap_{\gamma'>\gamma}\operatorname{ran}S_{\gamma'} .
                                                                    \tag{2}
$$
事实上 $(S_{\gamma'}-S_\gamma)z\to0$。对每个有理 $\beta$，$\nu<\beta<\min(\alpha,2)$，置 $x_\beta=(1-S_\beta)z$。每枚 $x_\beta$ 都可用 $M_{R_i^\beta,i}'$ 内多项式代价制备至误差趋零。$z$ 本身已有该条件，$S_\beta z$ 按定义逐精度有一致界，选精度充分慢地提高即可使制备界至多 $R_i$。归一化 $x_\beta$，按移动切口稿取混合真空的近似态 $\phi_{i,\beta}$。对 $u>\beta$ 定义
$$
       F_\beta(u)=\lim_\omega
           S_{\phi_{i,\beta}}(R_i^u)/\log R_i .
$$
有界且非增，所选近似态对整个 $u>\beta$ 相同。第二，$\gamma$ 在所有 $\beta<\gamma$ 的 $F_\beta$ 上都是导数有限的点。单调函数几乎处处可微，这些条件可同时满足。

可取 $T_i$ 使
$$
   \log T_i/\log R_i\longrightarrow_\omega\gamma,\qquad
   T_i\le R_i^\gamma,\qquad
     S_{\phi_{i,\beta}}(T_i/2)-S_{\phi_{i,\beta}}(T_i)\le C_\beta
               \quad(\text{每个固定有理 }\beta<\gamma).
                                                                    \tag{3}
$$
末式各自在超滤大集成立。为此取趋零的 $\delta_n>0$。给前 $n$ 个 $\beta$，可令 $\gamma-\delta_n>\beta$，并由导数条件保证
$F_\beta(\gamma-\delta_n)-F_\beta(\gamma)\le C_\beta'\delta_n$，$C_\beta'$ 独立于 $n$。在超滤大集上，$[R_i^{\gamma-\delta_n},R_i^\gamma]$ 内有至少 $c\delta_n\log R_i$ 个内部不交的二倍区间，每个 $\beta$ 的平均熵降至多 $C_\beta''$。按可和权重除以这些常数取平均可共选一个区间使每一固定 $\beta$ 的上盖独立于 $n$。令 $n$ 慢增即得 (3)。此步骤不用 $S_\gamma z$ 在某个严格更小指数已有精确代表。

按移动切口稿 (2)–(3)，每个 $[w_-(e^{iT_i b_i}x_{\beta,i})]$ 推进谱紧。因为 $x_\beta\to x$ 当 $\beta\uparrow\gamma$，正锥连续性给
$$
                       w_-=[w_-(e^{iT_i b_i}x_i)]
                                \quad\text{推进谱紧} .              \tag{4}
$$
所有代表任取，正代表的误差只依赖普通范数。由 (2)，$w_-$ 与真空正交，因为把未平移右楔的一致有界真空腿反移 $T_i$ 落在 (2) 所列交中，应用两正代表稿 (2)。因此 $w_-$ 在 $\ker P$。它和另一份 $w_+$ 还保能量、真荷紧性，按热核递推稿 (3) 后的证明。

## 纵位与四份额

在纵尺 $T_i/5$，$x$ 在两个横中心均只读纵位零。对 $z$ 由纵位稿直接得。证明投影后仍成立。每个固定的正侧尾支撑投影可提升至原普通右楔序列代数，见半侧提升稿。$S_\beta$ 的像对这个更小代数及伴随不变，故正尾仍消去 $S_\beta z$。任意负侧尾消去整个 $S_\beta$ 的像，因为支撑中的制备在纵位余量 $o(T_i)$ 且有共同上盖，只用纵位稿负尾的单侧版本。故 $x_\beta$ 在此尺两侧尾均为零，取极限得 $x$ 的结论。任意粗尺 $R_i^{\gamma'}$，$\gamma<\gamma'<2$，同理适用。

移后波 $[e^{iT_i b_i}x_i]$ 在细尺的两中心均读 $+5$，在粗尺仍读零。按移动切口稿 (4) 的两侧投影及反射，$w_+$ 在粗尺读零，细尺每个中心正负段均有正份额。按计数稿的四份独立质心和切片热核稿 (3)，
$$
    \lim_\omega K_{s,i}[w_{+,i}]\le C s^4\|x\|^2,\qquad
    \lim_\omega K_{s,i}[w_{-,i}]\le C s^2\|x\|^2,\qquad 0<s\le1.
$$
第二式用 (4) 和热核递推稿 (1)，包括原列正纵动量趋零的部分，因而常数与其尺度无关。$K_{s,i}$ 与纵移对易，故由该稿的乘法不等式 (3)，
$$
                         K_s[x]\le C s^3\|x\|^2 .                   \tag{5}
$$

## 回到局部波

$S_\gamma$ 的约化性给 $x=e^{-V/2}\mathcal X$，其中 $\mathcal X=(1-S_\gamma)\mathcal Z$ 仍满足同一增长与余弦不动。取偶 Schwartz 函数 $f$，$f(0)=1$，Fourier 支在 $[-1,1]$。由 (5) 先得
$\|\mathbf1_{a\le s^2}e^{-V/2}x\|\le C s^{3/2}\|x\|$。因 $b$ 正紧，按二幂求和得
$$
       \|f(L\sqrt{2ba})e^{-V/2}x\|\le C_f L^{-3/2}\|x\|
                                                  \qquad(L\ge1).
$$
与 $\mathcal X$ 配对，左侧向量可先把输入截到 $\sqrt U\le L$，误差在普通范数为指数小。输出遂支在 $\sqrt U\le2L$。对被删的各二幂段用传播、$e^{-V/2}$ 的快降和增长上盖，配对尾也趋零。由余弦不动，
$$
       \|x\|^2=\langle\mathcal X,e^{-V/2}x\rangle
               =\langle\mathcal X,f(L\sqrt{2ba})e^{-V/2}x\rangle
                         \longrightarrow0 .
$$
用的是 $q<3/2$。这与 (2) 前的非零性矛盾，遂得右侧 (1)。反射保 $V$、能量和增长条件，在反射波上重复即得左侧。
