# 互补通道上的同步创新

本页是有限表推导，改动[原格正交补全](../clock/completion.md)中**耦合两端的方法**。使用[中间尺度](../clock/window.md)的配平观测，$D=[0,1)^3$，$a_t,b_t$ 取物理密度单位。$F=X(1)+Y(1)$，$A=E F^2$。允许重复同一原站，两层乘数可不同。为避免后文的随机小分母，两端改取
$$
                  dP^\pm=(1+F_\pm)dP/H_0,\qquad
                  H_t=1+E_t F_+=1+E_t F_- .
$$
此改动不影响配平记录、$a_t,b_t$ 和 $J(t)$，只在端点归一中使用。$E_t$ 给定配平记录 $\mathcal Z_t$。两端截至 $T$ 的配平记录律相同，相对未定权记录律的密度为 $H_T/H_0$。本页记该共同记录加两端联合作图为 $P_*$，期望为 $E_*$。

## 两段观测与坐标

用细胞体积 $v=S^{-3}$，位置 $i$ 用细胞标号，$\Xi_i=(X_i,Y_i)$ 是该处**物理密度**。取 $v_t(i)=(p_t(i),-q_t(i))$，$u_t(i)=(q_t(i),p_t(i))$，$V_t(i)=v_t(i)\cdot\Xi_i$。在原来未定权试验中，先给出
$$
        dZ_i(t)=\sqrt v\, V_t(i)dt+dW_i(t),\qquad 0\le t\le T .
$$
整份记录给出后，再按 $0\le t\le T$ 给互补通道
$$
        dK_i(t)=\sqrt v\,u_t(i)\cdot\Xi_i\,dt+dW_i'(t).
$$
第二段的 $u_t$ 用第一段的整份记录计算，第二段开始时已经全部知道。两段真实噪声彼此独立，并独立于信号。各端在信号上按 $P^\pm$ 定权后，上述条件生成不变。对任何一端的单独试验，定义两份完整报告的细胞质量增量为
$$
           d\mathcal R_i(t)=\sqrt v\,[v_t(i)dZ_i(t)+u_t(i)dK_i(t)] .
                                                                    \tag{1}
$$
这里和后文的同一时标只用来作正交变换。给定信号时，漂移为 $v\Xi_i\,dt$，噪声为独立的方差速率 $v$ 的布朗运动，由[正交补全 (2)](../clock/completion.md)或可预测正交变换即得。仅在此单端生成中两段真实噪声独立。后面要同步的变量是第二段**创新**。

## 两端同一创新

给定 $\mathcal Z_T$，在两端分别用本端过滤下的均值 $m_t^\pm(i)$，即给出 $\mathcal Z_T$ 和至 $t$ 为止本端 $K^\pm$ 时的 $\Xi_i$ 均值，解
$$
 dK_i^\pm(t)=\sqrt v\,u_t(i)\cdot m_t^\pm(i)\,dt+dB'_i(t) ,
                      \qquad K^\pm(0)=0 .                          \tag{2}
$$
$B'$ 为同一组标准布朗运动，独立于 $\mathcal Z_T$。有限表下各端后验由指数似然给出。沿场坐标微分均值为协方差，有限表上一致有界，故 (2) 在有限时段唯一且无爆破。单端是真实观测的创新表示，单端后验均值在 $(\mathcal Z_T,B'_{[0,t]})$ 过滤下是鞅。也可从 (2) 反解本端 $B'$ 由记录决定，故共同过滤不增加单端信息。

在给出 $\mathcal Z_T$ 和第二段至 $t$ 后，若不加端点密度，后验的实场由
$$
      \eta_i^\pm(t)=\sqrt v\int_0^T v_r(i)dZ_i(r)
                          +\sqrt v\int_0^t u_r(i)dK_i^\pm(r)
$$
给出，残留的跨层键为
$$
              v\int_t^T p_r(i)q_r(i)dr\ X_iY_i .
$$
这是平方项直接抵消的结果，因每个坐标的平方确定。各端再乘 $1+F_\pm$。记 $M_t(\eta)$ 为不加端点密度的均值。任一给定场下，此表正关联，而 $1+F_+$ 递增、$1+F_-$ 递减。故
$$
        m_t^+\ge M_t(\eta^+(t)),\qquad
        m_t^-\le M_t(\eta^-(t)) .
$$
$M_t$ 对实场逐项递增。这些性质只要求未加端点密度的后验为铁磁表。

令 $d_t=m_t^+-m_t^-$。两场之差满足
$$
                  \Delta\eta_i(t)=v\int_0^t
                         u_r(i)[u_r(i)\cdot d_r(i)]\,dr .          \tag{3}
$$
当所有场差非负时，右侧速度逐项非负。由 Lipschitz 比较即得 $\Delta\eta\ge0,d_t\ge0$。具体地，即使有部分差为负，$d_t$ 负部的最大值也由常数乘 $\Delta\eta$ 负部的最大值上盖，再用 (3) 和 Grönwall。于是 $d_t(i)$ 的两分量均为非负鞅，且
$$
        H_T E_*[d_t(i)\mid\mathcal Z_T]=(a_T(i),b_T(i)).
                                                                    \tag{4}
$$
在 $t=T$ 有 $\eta^\pm(T)=\mathcal R_T^\pm$。两层普通后验只加实场，写 $m_i^e(y)$ 为本层普通完整报告 $y$ 对第 $i$ 处的估计，如[包络稿](envelope.md)。则
$$
        d_T^e(i)\ge m_i^e(\mathcal R_T^{e,+})
                      -m_i^e(\mathcal R_T^{e,-})\ge0.               \tag{5}
$$

## 任一早期时标的共同位移

定义非负权与共同速度
$$
    w_s(i)=\min(p_s(i),q_s(i))u_s(i),\qquad
                   D_s(i)=w_s(i)\cdot d_s(i) .
$$
$w_s$ 属于第一段 $s$ 时的过滤，$D_s$ 使用全部第一段记录和第二段至 $s$。由 (3)，两层完整报告质量的差在每个细胞均至少为 $v\int_0^T D_s(i)ds$。由 (4) 及 $a,b$ 的鞅性，
$$
              H_0 E_*D_s(i)=E\min(a_s(i),b_s(i)),\qquad
              H_0 E_*\sum_i vD_s(i)=A J(s).                       \tag{6}
$$
最后一次均值也有
$$
               A J(T)\ge H_0 E_*\sum_i v\min(d_T^X(i),d_T^Y(i)).
                                                                    \tag{7}
$$
这由 (4) 和取小的凹性。与[原补全 (3)](../clock/completion.md)不同，此处在 (3) 里出现的是**两个后验均值的差**，不必先耦合原自旋。

## 全报告普通均值的矩

对三维原格，采用[空间稿 (1)–(2)](../limit/space.md)的零场二点上盖及真实仪器下四阶以上矩。对全部固定 $p\ge1$，有
$$
           \|m_t^\pm(i)\|_{L^p(P_*)}\le C_p(1+\sqrt T),
                  \qquad 0\le t\le T.                             \tag{8}
$$
由单端鞅性只需 $t=T$。在给定完整末值时，不加倾斜的后验两层独立，加入 $1+F_\pm$ 使每个密度均值的变化绝对值不超过
$$
    \left|\operatorname{Cov}(\Xi_{i,e},F_\pm\mid\mathcal R_T)\right|
                \le\operatorname{Cov}(\Xi_{i,e},F\mid\mathcal R_T)
                \le C .
$$
第一步用了归一因子至少一，第二步用了 FKG 和 $F=F_+-F_-$，最后用单层实场支配和零场行和。普通完整均值在原先验生成下的 $2p$ 阶范数至多 $C_p\sqrt T$，用端点密度的一致二阶界转给两端即可。
