# 从高温侧的块磁化方差逼近临界点

**状态**　三维临界非高斯子列仍开放。已证明真实磁化差分在每个近临界高温态都会转为下降，并在剩余幂边际定位了第一次下降的场强。是否能在匹配场强的固定倍数内看到这次转折，仍待证明。

**本轮结论**　令 $t=\beta_c-\beta$，$\Delta(h)=m_\beta(h)/h-m_\beta(2h)/(2h)$，$H_1$ 为首次满足 $\Delta(2h)\le\Delta(h)$ 的场强。在 $p_*=3/2$ 分支上，$H_1=t^{3/2+o(1)}$。沿子列 $H_1/h_0$ 有界与高温四点振幅 $A$ 有正下界等价，其中 $h_0=\sqrt\chi/(r^{3/2}u_r)$。若 $q_c(n)\asymp n^{-3/2}(\log n)^a$，则 $H_1/h_0\le C(\log r)^{18a+3}$。够长的倍增场强区间内至少 $2/3-o(1)$ 的步有差分下降。在单个确定场强 $h_b=\sqrt{6\chi/D}$ 上，比值与 4 的距离至少为 $c/(1+\chi D_6/D^2)$。零场 FK 簇的临界体积尾在幂边际为 $v^{-1/3+o(1)}$，并已定量估计真实场中键图重排后保留的非线性响应比例。[三场强的首次转折](response-crossover.md) · [原 FK 簇与场重加权](fk-field-scale.md)

**三场强判据**　令 $f(h)=m_\beta(h)/h$，取 $h=\sqrt{\chi}/(r^{3/2}u_r)$，其中 $r=\lceil\xi_{\exp}\rceil$、$u_r=\sum_{Q_r}G_c$。若 $[f(2h)-f(4h)]/[f(h)-f(2h)]$ 沿一列高温态与 4 保持正距离，就有四个互离磁窗见证临界非高斯子列。用六点 Ursell 积分控制三阶磁化响应的相对误差后，此条件与 $A=-m_\beta'''(0)/(r^3u_r^2)$ 沿子列有正下界等价。在方差减半点，取 $h=(\log R)^{1/4}/\sqrt{V_\beta(R)}$，真实均匀场的磁化率损失 $\chi-m_\beta(h)/h$ 沿已有尺度列至少为 $c u_R/\sqrt{\log R}$。另得一个只用半响应场与磁化率分位半径的判据。[三场强比值、六点估计及选温读数](cubic-response.md)

**前轮结论**　固定 $0<\theta<1$，在同一列无穷多个尺度上，四个固定、彼此分离的磁窗从方差比例 $\theta$ 到临界点都有 $c_{\theta,w}/\log R$ 的归一化四阶缺口，允许二点函数任意振荡。高温零动量四点积分的远尾与近点融合均可显式控制，因此 $\limsup A>0$ 足以把常数缺口传回临界点。[尺度列与四点积分](thermal-four-point.md)

**前次检验**　在 \(q_c(r)\asymp r^{-3/2}(\log r)^a,\ a\ge0\) 下，方差减半后，半径 \(R\) 内的平方二点和损失比例介于 \(c/\log R\) 与 \(C\log\log R/\log R\)；单盒首碰估计在每个大尺度给出 \(c/\log R\)。其中有界振幅 \(a=0\) 的临界非高斯分支已有仓内独立判据覆盖。[振幅峰判据](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/adaptive-bubble-doubling.md)

**路线**　在零场改变原模型的温度，用块方差选温，用 Ursell 函数的单调性传回精确临界点。下面也给出一个同时耦合若干磁窗的误差界，区分温度扰动何时可忽略、何时已改变块磁化的涨落。所有 \(o(1)\) 指幂指数时均指对数比的极限。

## 选温与传回

以 \(G_\beta(x)=\langle\sigma_0\sigma_x\rangle_{\beta}^{\rm f}\)、\(q_\beta(r)=G_\beta(re_1)\) 记三维最近邻、零场原格二点。下标 \(c\) 指 \(\beta_c\)。取一个固定的光滑非负紧支撑函数 \(w\)，在某个开盒内有正下界，支撑的最大范数直径小于 1（固定长度单位）。写 \(w_x=w(x/R)\)、\(S_R=\sum_x w_x\sigma_x\)、
\[
 V_\beta(R)=\langle S_R^2\rangle_\beta,\qquad
 b_\beta(R)=-\kappa_{4,\beta}(S_R)/V_\beta(R)^2 .
\]
固定 \(0<\theta<1\)，定义 \(\beta_R<\beta_c\) 使 \(V_{\beta_R}(R)=\theta V_c(R)\)。对充分大 \(R\) 存在这个温度：独立态方差为 \(O(R^3)\)，而 \(V_c(R)/R^3\to\infty\)（正平台内求和及临界磁化率发散）。高温侧连续，且由自由边界耗尽和 GKS，\(\lim_{\beta\uparrow\beta_c}V_\beta(R)=V_c(R)\)。方差单调，以下估计对任一这样的解成立。有限支撑的可观测量一律在选定温度的无限体积自由态求值。

Camia–Jiang–Newman 定理给出每个带重复指标的 \(-u_4\) 随铁磁耦合单调增加。逐项乘非负的四个 \(w_x\)，在有限体积求和后取自由边界极限，得到精确的单向比较
\[
                   b_c(R)\ \ge\ \theta^2 b_{\beta_R}(R).                 \tag{1}
\]
这里两边各用自己的方差。取 \(\theta=1/2\) 就得到开头的因子。一列正的常数见证在已有的方差归一场紧性与矩传递下给出非高斯子列，测试函数始终为同一个 \(w\)。[Ursell 单调性](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151) · [场紧性及矩传递](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 高温尺度的定位

令 \(t=\beta_c-\beta>0\)，\(\chi(t)=\sum_xG_\beta(x)\)，\(B(t)=\sum_xG_\beta(x)^2\)，\(B_c(R)=\sum_{|x|_\infty\le R}G_c(x)^2\)。设
\[
              p_*=\liminf_{r\to\infty}-\log q_c(r)/\log r.
\]
仓内已有结论给 \(p_*<3/2\) 时的临界非高斯子列。以下在 \(p_*\ge3/2\) 下推导，不假定正则变动、临界指数存在或场论标度关系。[严格幂分支与四源估计 (2)](../20261205-four-source-bubble/four-point.md)

对任意小 \(\epsilon>0\)，\(q_c(r)\le C_\epsilon r^{-3/2+\epsilon}\)。MMS 给 \(q_\beta(|x|_1)\le G_\beta(x)\le q_\beta(|x|_\infty)\)。Duminil-Copin–Panis 定理 1.3 的分母在三维至多为
\[
 C\left[\sum_{|x|_\infty\le4r}G_c(x)+r\sum_{j\le4r}(j+2)q_c(j)\right]
 \le C_\epsilon r^{3/2+\epsilon}.
\]
故 \(\beta\) 接近 \(\beta_c\) 且 \(r_0\le r\le L(\beta)\) 时 \(q_\beta(r)\ge c_\epsilon r^{-3/2-\epsilon}\)，其中 \(L\) 是该文定义的 sharp length。在临界点 \(L=\infty\)，从而 \(p_*=3/2\)，在全空间有 \(G_c(x)=|x|^{-3/2+o(1)}\)，且 \(V_c(R)=R^{9/2+o(1)}\)。最后一步从正平台内的点对求和得到下界，从整个支撑内求和得到上界。[Duminil-Copin–Panis，定理 1.3、式 (1.11)、(1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1)

对 \(B(t)\) 在半径 \(r=\lceil\chi(t)\rceil\) 分割。内区用 \(G_\beta^2\le G_c^2\)，外区一个因子用 \(C_\epsilon r^{-3/2+\epsilon}\)，另一个全空间求和为 \(\chi(t)\)。故 \(1+B(t)\le C_\epsilon \chi(t)^{2\epsilon}\)。置 \(y=1/\chi\)，Aizenman–Graham 的热微分下界及 Lebowitz 上界给 \(c/(1+B(t))\le y'(t)\le6\) 于临界附近。由 \(y(0)=0\) 积分 \(y^{-2\epsilon}y'\ge c_\epsilon\)，并用 \(y\le6t\)，可得
\[
                  \chi(t)=t^{-1+o(1)},\qquad B(t)=t^{o(1)}.             \tag{2}
\]
此处 \(B(t)=t^{o(1)}\) 容许发散。在 \(L\) 的固定小比例处用上述近临界下界，在 \(L(\log L)^2\) 以内用临界上界，更远处用 Duminil-Copin–Panis 的指数尾 (1.11)，得 \(\chi(t)=L^{3/2+o(1)}\)，故 \(L=t^{-2/3+o(1)}\)。同一分割在求和中插入 \(|x|^k\)，给每个固定 \(k>0\) 的矩相关长度 \(\xi_k=t^{-2/3+o(1)}\)。因此单是高温侧 \(\log\chi/\log(1/t)\) 或 \(\log\xi_2/\log(1/t)\) 有偏离 \(1\) 或 \(2/3\) 的聚点，就足以推出临界非高斯子列。另由 Aizenman–Fernández (1.9)、(1.10) 对任意小的泡图幂次应用，可得同一分支 \(m(\beta_c,h)=h^{1/3+o(1)}\)、\(m^+(\beta_c+t,0)=t^{1/2+o(1)}\)。这些是条件结论。[热微分不等式 (A.4) 与磁化界](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

高温响应还有位置上一致的估计。把 \(\partial_\beta G_\beta(x)\) 写成与各边能量的协方差之和，用 Lebowitz 不等式上盖为两种交叉配对。平移及 Cauchy–Schwarz 给
\[
 0\le\partial_\beta G_\beta(x)\le6B(t),\qquad
 0\le G_c(x)-G_{\beta_c-t}(x)\le6\int_0^t B(s)\,ds .                 \tag{3}
\]
高温区可先在紧温区间积分，再取临界端点极限。因而 \(V_c-V_\beta\le6(\sum_x w_x)^2\int_0^tB(s)\,ds\)。在 \(t_R=\beta_c-\beta_R\)，另有 \(\theta V_c\le\|w\|_\infty(\sum_x w_x)\chi(t_R)\)。后者先给 \(t_R\to0\)，再用 (2) 给 \(t_R\le R^{-3/2+o(1)}\)；前者用固定方差损失和 (2) 给反向估计。因此
\[
                       t_R=R^{-3/2+o(1)},\qquad L(\beta_R)=R^{1+o(1)}.   \tag{4}
\]
等式 (4) 在幂指数上定位选温；它未确定 \(L(\beta_R)/R\) 的极限。

## 方差能够控制多少扰动

下述耦合对任意 \(0\le\beta_0\le\beta_1\le\beta_c\) 成立。将两份自由边界 FK 配置单调耦合，使 \(\beta_0\) 的每个簇包含于 \(\beta_1\) 的某个簇。对每个大簇，把其中的小簇依次赋予原窗质量 \(w_i=\sum_{x\in C_i}w_x\)，总量为 \(W\)。给所有小簇独立对称符号；在每个 \(W>0\) 的大簇内以 \(w_i/W\) 独立抽一个子簇，把它的符号赋给大簇。零质量大簇另抛硬币。条件于两份边配置，大簇的符号仍独立对称，因此两端都是正确的 Edwards–Sokal 自旋律。可在有限盒中做，再对有限窗自旋取联合分布子列。

条件于两份边配置和全部小簇符号，大簇窗磁化的均值恰为小簇窗磁化。在非负主窗上得到精确平方误差 \(V_{\beta_1}-V_{\beta_0}\)。同一个耦合对每个 \(|f_x|\le w_x\) 给
\[
 \mathbb E\left|\sum_x f_x(\sigma_x^{(1)}-\sigma_x^{(0)})\right|^2
                    \le V_{\beta_1}(R)-V_{\beta_0}(R).                  \tag{5}
\]
确实，给定大簇选中子簇 \(j\)，写 \(f_i=\sum_{x\in C_i}f_x\)。对符号平均，该簇的误差为 \((\sum_{i\ne j}f_i)^2+\sum_{i\ne j}f_i^2\)，以 \(w_i\) 替代即得上界。不同大簇的交叉项均为零。

取 \(R=\lfloor t^{-s}\rfloor,\ s>0\)，以 \(\sqrt{V_c(R)}\) 归一化。在幂边际，若 \(s<2/3\)，(2)、(3)、(5) 给同一耦合下每个受控探针的均方误差至多 \(t^{1-3s/2+o(1)}\)。若 \(s>2/3\)，高温主窗的归一化方差至多 \(C R^3\chi(t)/V_c(R)=t^{3s/2-1+o(1)}\to0\)，临界主窗则有单位方差。选温曲线位于这两种行为之间；(1) 在那里仍然可用。

## 方差减半后的实际泡图

进一步取 \(q_c(r)\asymp r^{-3/2}(\log r)^a,\ a\ge0\)。以下常数允许依赖 \(w,\theta,a\)。记 \(\ell=\log R,\ k=2a+1\)。由 MMS 壳求和
\[
       V_c(R)\asymp R^{9/2}\ell^a,\qquad B_c(R)\asymp\ell^k.
\]
和 (2) 的分割相同，给 \(1+B(t)\le C(\log\chi(t))^k\)。由 (2) 可换为 \(C(\log(1/t))^k\)，故由热微分下界在 \([t/2,t]\) 上积分有 \(\chi(t)\le Ct^{-1}(\log(1/t))^k\)。代回 (3)、选温的两个方差界和 (4)，得到
\[
  cR^{-3/2}\ell^{-a-1}\le t_R\le CR^{-3/2}\ell^{a+1},
  \qquad \sup_x (G_c-G_{\beta_R})(x)\le CR^{-3/2}\ell^{3a+2}.          \tag{6}
\]
固定 \(K>(2/3)(2a+3)\)，令 \(r=\lfloor R/\ell^K\rfloor\)。MMS 给整个 \(Q_r\) 内 \(G_c(x)\ge cR^{-3/2}\ell^{a+3K/2}\)，故在该盒内 \(G_{\beta_R}/G_c\ge1-O(1/\ell)\)。外段 \(r<|x|_\infty\le R\) 的临界泡质量至多 \(C\ell^{2a}\log\ell\)，除以 \(B_c(R)\) 至多 \(C\log\ell/\ell\)。于是
\[
  1-C\,\frac{\log\log R}{\log R}
     \ \le\ \frac{\sum_{x\in Q_R}G_{\beta_R}(x)^2}{B_c(R)}\ \le\ 1 .    \tag{7}
\]
证明也适用于把分子半径换成任一固定正比例 \(\lambda R,\ 0<\lambda<1\)。

也能从固定的方差损失推出泡图实际减少了多少。写 \(D(z)=G_c(z)-G_{\beta_R}(z)\ge0\)，\(A(z)=\sum_x w_xw_{x+z}\le CR^3\)。由支撑直径可知 \(A\) 在 \(Q_R\) 外为零。小于 \(\eta R\) 的距离对 \(\sum A D=(1-\theta)V_c\) 的贡献至多 \(CR^3\sum_{|z|\le\eta R}G_c(z)\le C\eta^{3/2}R^{9/2}\ell^a\)（此处及下文的盒均用最大范数）。固定足够小的 \(\eta=\eta(\theta,w)>0\)，余下环带必须负担至少 \((1-\theta)V_c/2\)。在该环带上用 Cauchy–Schwarz，再用 \(G_c^2-G_{\beta_R}^2\ge D^2\)，得到
\[
 \sum_{\eta R\le |z|_\infty\le R}(G_c^2-G_{\beta_R}^2)(z)
       \ \ge\ c R^{-9}(1-\theta)^2 V_c(R)^2\ \ge\ c_\theta\ell^{2a}.       \tag{7a}
\]
因此整个 \(Q_R\) 内泡图实际损失的比例夹在 \(c_\theta/\log R\) 与 \(C_\theta\log\log R/\log R\) 之间。

最后直接在选定的高温态估计四阶缺口。分距离求和，任意充分小的固定 \(\delta>0\) 给
\[
 V_{\beta_R}(R)
 \le C R^3\sum_{|z|_\infty\le\delta R}G_c(z)+ C R^6 q_{\beta_R}(\lfloor\delta R\rfloor).
\]
首项至多 \(C\delta^{3/2}R^{9/2}\ell^a\)（对固定 \(\delta\)，取充分大 \(R\)）。先依 \(\theta,w\) 选 \(\delta\)，使其小于 \(\theta V_c/2\)。于是 \(q_{\beta_R}(\lfloor\delta R\rfloor)\ge c_\theta q_c(R)\)。在 \(w\) 的正平台内取四枚互离小盒及第五枚盒 \(D\)，边长均为 \(c_\delta R\)，使四个端 \(x_i\) 到 \(D\) 中任一点的最小距离 \(\gtrsim_\delta R\)、最大 \(\ell^1\) 距离 \(<\delta R\)。于是在 \(D\) 上 \(G_{\beta_R}(z-x_i)\asymp_\theta q_c(R)\)，下界来自刚证的选温估计，上界来自临界二点。

应用已有的**有限图**四源首碰不等式，取确定权 \(1_D\)，再取自由边界极限。这条换源不等式对任意铁磁耦合成立。用 \(q=q_c(R)\) 简写，其分子为 \((\sum_{z\in D}\prod_iG_{\beta_R}(z-x_i))^2\asymp R^6q^8\)。分母为两个配对二次式平方根之和的平方；每种配对的二次式均与 \(q^4\sum_{z,z'\in D}G_{\beta_R}(z-z')^2\) 可比。用 \(D\) 的同心半盒作下界并应用 (7)，该和与 \(R^3 B_c(R)\) 可比。因此这个估计对每组选定外端给出的右端与 \(q^2/\log R\) 可比。四个小盒各有 \(\asymp R^3\) 个格点，将非负缺口求和并用 \(V_{\beta_R}^2\asymp R^{12}q^2\) 归一，得到
\[
                 b_{\beta_R}(R)\ge c_{\theta,w,a}/\log R
                 \qquad\text{对所有充分大的 }R .                       \tag{8}
\]
[原有限图首碰不等式 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L192-L204)

(7) 是选温后真实二点的平方和估计。它解释了这个单盒四源检验在亚临界已有固定方差损失时仍损失一个对数。要沿此路线从 (1) 得到非高斯子列，剩下的是在选温曲线上控制超出 (8) 的真实四阶缺口，或从高温原律排除 (2) 的幂指数。