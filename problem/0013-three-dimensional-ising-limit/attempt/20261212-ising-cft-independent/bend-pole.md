# 从有限时间的形状导数提取孤立径向能级

采用[微弯谱连续性 (1)](bend-spectrum.md)，固定一种翻号奇类型 $i=T,S$，选球内磁柱多项式 $F$ 在 $\theta=0$ 检出最低态，支在远离底面、球心和单位球面的固定内环。可直接用单磁窗并按镜类型投影。记
$$
            a_n(\theta)=\langle [F]_\theta,P_\theta^n[F]_\theta\rangle,
            \qquad
            R_\theta(z)=\sum_{n\ge0}a_n(\theta) z^n .
$$
则在避开 $R_0$ 的**算子**极点 $\{1/\lambda:\lambda\in\operatorname{spec}(P_0),\lambda>0\}$ 的每个复紧集上，存在解析 $R^{[1]}$ 和 $\eta'>0$，使
$$
                 R_\theta=R_0+\theta R^{[1]}+O_K(|\theta|^{1+\eta'}).
                                                                            \tag{1}
$$
$R^{[1]}$ 在零附近的系数为 $a_n'(0)$，在第一算子极点附近至多有二阶极点。这将给出最大特征值的一阶展开，即使不知道不同角的球面空间之间有任何范数光滑的识别。

## 先在小盘求导

有统一 $C,\eta>0$，
$$
             |a_n'(0)|\le C(n+1),\qquad
             |a_n(\theta)-a_n(0)-\theta a_n'(0)|
                                  \le C^{n+1}|\theta|^{1+\eta}.             \tag{2}
$$
用反射配对，在半径固定和半径 $2^n$ 的两份窗口上读数，含伸缩磁单位。两组读数的乘积在各角上有统一一次范数上盖，由同律伸缩和二次矩。按[单臂 (1)–(3)](ray-motion.md)将动臂朝 $+x$ 转动。每个 $[s,2s]$ 的管宽可统一取为 $c s$，因为两窗的方向离动臂有固定余量。在 $1\lesssim s\lesssim 2^n$ 内对位移的壳函数只用固定上盖，其余档用 $\min(s,2^n/s)^{1+\epsilon}$，即得导数界。

为核余项，置 $t=|\tan\theta|,\rho=t^\kappa$，$\kappa$ 如[单臂证明](ray-motion.md#一阶项不保留已经转过的部分)。若 $2^n\le \rho^{-1/2}$，仍仅保留 $\rho\le s\le1/\rho$，外侧余项至多 $C t\rho^{(1+\epsilon)/2}$。各中间档模板距两窗均至少 $c s$，两窗距已变动的整段至少正常数，故该证明的 $t^\epsilon\rho^{-3-\epsilon}$ 及 $\rho^\zeta$ 比较保留，所用中间律的密度乘积至多 $\exp(C(n+1)t)$。求和后有同一严格大于一次的幂。若 $2^n>\rho^{-1/2}$，取 $C$ 足够大，仅用各 $a_n$ 有界与导数上盖即得 (2)。所以在固定小盘有 (1)，可以逐系数求导。

## 极点外的损失可任意小

以谱展开将 $R_\theta$ 亚纯延拓，即取 $(1-zP_\theta)^{-1}$ 的该矩阵元。依[谱连续性](bend-spectrum.md)在避开极限算子极点的固定紧集上统一有界。对任意 $|\theta|/2\le|\varphi|\le|\theta|$，比较两份差商的差 $Q$，两符号均可取。在小圆盘 $|z|\le r$ 它至多 $C|\theta|^\eta$，任意所述紧集上至多 $C_K/|\theta|$。

说明如何传播此估计。取避极点的目标紧集，外圆 $|z|=A$ 不过极点。在 $r<|z|<A$ 内挖去绕有限枚极点的极小圆盘。可将外圆及所挖小圆在目标紧集上的总调和测度压至任意小。具体外圆的上盖为 $\log(|z|/r)/\log(A/r)$。固定 $A$ 后，圆心 $p$、半径 $h$ 的孔由 $\log(3A/|z-p|)/\log(3A/h)$ 上盖。先放大 $A$，后缩小有限个 $h$ 即可。对 $\log|Q|$ 用最大原理，因而对任意 $0<\eta'<\eta$ 均得 $|Q|\le C_K|\theta|^{\eta'}$。沿二幂减小步长，相邻及任意同阶步长的差可和，得到 (1) 的双侧导数及余项。

取只含第一极点的固定小围道。按谱连续性其中只有一个简单本征值所给的可能极点。设 $\lambda_\theta=2^{-d_i(\theta)}$，$w_\theta$ 为相应投影范数平方。围道的两个矩
$$
       -\oint R_\theta(z)\frac{dz}{2\pi\mathrm i}=\frac{w_\theta}{\lambda_\theta},
       \qquad
       -\oint z R_\theta(z)\frac{dz}{2\pi\mathrm i}
                                      =\frac{w_\theta}{\lambda_\theta^2}
$$
均有 (1) 的展开，$w_0>0$，故 $\lambda_\theta,w_\theta$ 也有同样精度。减去 $w_\theta/(1-z\lambda_\theta)$ 后围道内全纯，最大原理可将差商极限传入。由此 $R^{[1]}$ 在第一极点只有上述单项导出的主部。在下一算子极点前选半径稍大于 $1/\lambda_0$ 的圆取系数，有某 $\lambda'<\lambda_0$ 使
$$
          a_n'(0)=w_0'\lambda_0^n
                  +n w_0 \lambda_0^n \lambda_0'/\lambda_0+O((\lambda')^n).
                                                                            \tag{3}
$$
未对任意高能谱假定统一的分离半径。
