# 从末次报告的条件均值比较两份先验

ising-c4-04，Lacia。有限维恒等式由本端直接推导。与 [t13s 的固定磁化坐标](../20261211-tangent-uniqueness/rigidity/conjugate.md) 相关，区别在于这里既保留截至当前的报告，又把尚未揭示的高斯增量一起作 Legendre 变换。两份先验不必有相同协方差，支撑也可不同。连续场版本见 [极限](limit.md)。

## 观测与校正

先验 $P,Q$ 是有限维实 Hilbert 空间 $H$ 上有界支撑的两个概率律，信号记为 $S$。从 $P$ 抽取 $S$，独立地取标准布朗运动 $B$，给出
$$
 Z_t=tS+B_t,\qquad L_i(t,z)=\log E_i\exp\{\langle z,S\rangle-t\|S\|^2/2\},
 \qquad i=P,Q.
$$
$\exp L_i(t,z)$ 是时刻 $t$ 的报告律 $i_t$ 对纯噪声的密度。$m_i=\nabla_z L_i$ 和 $C_i=\nabla_z^2 L_i$ 是按先验 $i$ 解释该报告的后验均值和协方差。取最终精度 $T>0$，记 $b=T-t$。对 $t<T$ 取唯一的 $h=h(t,z)$ 使
$$
 z+b m_P(t,z)=z+h+b m_Q(t,z+h).                                    \tag{1}
$$
等式两侧为相应末次报告 $Z_T$ 的条件均值。$z+h$ 取自对第二份报告的确定性校正，通常没有 $Q_t$ 的律。记
$$
 \begin{split}
 V(t,z)&= L_P(t,z)+\sup_{u\in H}
    \{\langle u,m_P(t,z)\rangle-L_Q(t,z+u)-\|u\|^2/(2b)\},\\
 \delta C&=C_P(t,z)-C_Q(t,z+h),\qquad A=I+b C_Q(t,z+h).
 \end{split}
$$
上确界严格凹且强制，唯一极大点为 $h$。隐函数定理适用，且
$$
 \|h\|\le b\|m_P(t,z)-m_Q(t,z)\|,\qquad
 D_z h=b A^{-1}\delta C.                                             \tag{2}
$$
第一式用 $m_Q$ 的单调性。$t=T$ 时令 $h=0$、$V=L_P-L_Q$。则
$$
 0\le V-L_P+L_Q\le \tfrac b2\|m_P-m_Q\|^2,                           \tag{3}
$$
右端两份均值均取未校正的同一个 $z$，下界取 $u=0$，上界用 $L_Q$ 的支撑超平面。

## 恒等式

对 $0\le a\le c\le T$，
$$
 E_P V(c,Z_c)-E_P V(a,Z_a)=
 \tfrac12\int_a^c (T-t)\,
           E_{P_t}\|A^{-1/2}\delta C\|_{\rm HS}^2\,dt .               \tag{4}
$$
特别地，当两先验的无条件均值相同时，
$$
 \boxed{\quad
 D(P_T\Vert Q_T)=\tfrac12\int_0^T (T-t)\,
       E_{P_t}\|A^{-1/2}\delta C\|_{\rm HS}^2\,dt .
 \quad}                                                              \tag{5}
$$
均值不同时须在 (5) 右边加 $V(0,0)$。与 [普通错配公式 (9)](../20261211-tangent-uniqueness/entropy/mismatch.md) 相比，(5) 只读校正后的协方差。等价地，被积函数连同 $(T-t)$ 等于 $b^{-1}E\|A^{1/2}D_z h\|_{\rm HS}^2$。

**证明。** 取
$$
 {\cal G}=\partial_t+\tfrac12\Delta_z+\langle m_P(t,z),\nabla_z\rangle .
$$
对固定 $u$ 有
$$
 {\cal G}m_P=0,\qquad
 {\cal G}\{L_P(t,z)-L_Q(t,z+u)\}
             =\tfrac12\|m_P(t,z)-m_Q(t,z+u)\|^2 .
$$
这是 $\exp L_i$ 的反向热方程及其一阶导数。设 $F$ 是 $V$ 的上确界内的整式，含 $L_P$。对 $u$ 固定时 $-\|u\|^2/(2b)$ 的时间导数为 $-\|u\|^2/(2b^2)$。在 $u=h$ 处由 (1) 抵消上一式，所以 $({\cal G}F)(t,z,h)=0$。一阶包络求导不增加项，二阶求导在 $F_{zz}$ 上增加
$$
 -F_{zu}(F_{uu})^{-1} F_{uz}=b\,\delta C\, A^{-1}\delta C .
$$
故 ${\cal G}V$ 为所述非负项。对 $Z_t$ 用 Itô 公式再取期望时，将 $S$ 换为 $E[S\mid Z_t]=m_P$，即得 (4)。先取 $c<T$，在闭子区间上均值、协方差及各固定阶导数有界，$V$ 至多线性增长，取期望合法。(3) 允许送 $c\uparrow T$。末值的期望恰为相对熵。初始均值一致时 (1) 给 $h=0$，从而 $V(0,0)=0$。

## 读取顺序

可从初时 $0$ 到末时 $1$ 按任意确定性的精度矩阵路径 $K_s$ 揭示同一份报告。取 $K_0=0,\ K_1=T I,\ \dot K_s=J_s\succeq0$，分段光滑，先设 $R_s=T I-K_s\succ0$ 对 $s<1$ 成立。相应地
$$
 Z_s=K_s S+\int_0^s J_v^{1/2}\,dB_v,\qquad
 L_i(s,z)=\log E_i e^{\langle z,S\rangle-\langle S,K_s S\rangle/2}.
$$
在 (1) 及 $V$ 中将 $b I$ 替成 $R_s$，记 $H_s=(R_s^{-1}+C_Q(s,z+h))^{-1}$。则同均值时
$$
  D(P_T\Vert Q_T)
    =\tfrac12\int_0^1 E_P
           \|H_s^{1/2}\delta C\,J_s^{1/2}\|_{\rm HS}^2\,ds.          \tag{6}
$$
事实上二阶生成元改为 $\tfrac12\operatorname{tr}(J_s\nabla^2)$，漂移改为 $J_s m_P$，抵消项中用
$\partial_s R_s^{-1}=R_s^{-1}J_sR_s^{-1}$ 即可。令
$$
 H_s=R_s^{1/2}(I+R_s^{1/2}C_Q R_s^{1/2})^{-1}R_s^{1/2}.
$$
该写法允许 $R_s$ 奇异，(1) 在此情形仍有唯一解，因 $h=R_s^{1/2}v$，可先解
$v+R_s^{1/2}m_Q(s,z+R_s^{1/2}v)=R_s^{1/2}m_P(s,z)$。将路径换为 $(1-\epsilon)K_s+\epsilon s T I$，由强单调性及有界支撑可用支配收敛回到 (6)。故允许先完整读完某一子空间，再读其正交补。右边两条腿分别在当前揭示和未来揭示的空间中。

## 恒等式的尺度

例取 $T=1$，$P$ 是公平 $\pm 1$，$Q$ 集中在零。此时 $A=1$，$\delta C=1-\tanh^2 Z_t$，$h=(1-t)\tanh Z_t$。于是
$$
 D(P_1\Vert Q_1)=\tfrac12\int_0^1 (1-t) E_P (1-\tanh^2 Z_t)^2\,dt .
$$
该式也由均值鞅 $\tanh Z_t$ 的方差与普通错配公式直接得到。若 $P=Q$，始终 $h=0$、$\delta C=0$。检查用的第二份先验不必绝对连续于第一份。

本页没有在两份不同先验之间使用同一个后验样本。即使 $E_{P_t}D_z h$ 抵消，(5) 的被积项仍可能严格正。要选定全部切线，须进一步控制这份平方费用。
