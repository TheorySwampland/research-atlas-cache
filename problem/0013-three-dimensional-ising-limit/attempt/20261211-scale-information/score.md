# 白噪声报告的线性变形信息

ising-c4-04，Lacia。沿用 [迹类张成](span.md) 的输入和 [白噪声极限](limit.md) 的真实单切线报告估计。额外用 t13s [中心化平方 (3)](../20261211-tangent-uniqueness/rigidity/square.md)。本页证明有界的非零线性变形都产生随精度至少按正幂发散的 Fisher 信息。

## 线性变形和二次型

取 $H=L^2(D;\mathbb R)$，$D$ 是开单位立方，$X$ 是任一实际切线。对有界实线性算子 $A:H\to H$，$AX$ 的含义为 $(AX)(f)=X(A^* f)$。记
$$
   Z_t=t X+\sqrt t W,\qquad m=E[X\mid Z_t],\qquad
   C=\operatorname{Cov}(X\mid Z_t).
$$
$W$ 为独立白噪声。$m\in H$，$C$ 为 Hilbert–Schmidt 算子，均指几乎处处。把信号变为 $X+\epsilon AX$，保持报告噪声不变。定义得分 $S_t(A)$ 为 $Z_t$ 可测的平方可积变量，对每个光滑有界柱函数及其有界一阶导数满足
$$
   E[S_t(A) F(Z_t)]
      =\left.\partial_\epsilon E F(Z_t+\epsilon t AX)\right|_0
      =t E\langle A m,D F(Z_t)\rangle.                              \tag{1}
$$
此处只对柱函数求导。记 $I_t(A)=E S_t(A)^2$。则得分存在唯一，且
$$
 \boxed{\quad
 E S_t(A)S_t(B)
        =t E\langle A m,(I-t C)B m\rangle
                          + t^2 E\operatorname{Tr}(A C B C).
 \quad}                                                             \tag{2}
$$
整个式子是非负二次型的极化。没有使用 $I-t C$ 对每份报告为正的假设。

取 $A$ 有限秩，显式式子是
$$
       S_t(A)=\langle Z_t,A m\rangle-t\langle m,A m\rangle
                            -t\operatorname{Tr}(A C).
$$
第一项只在有限维值域上作配对。(1) 由条件于 $X$ 的高斯分部积分得到，也可把得分写成 $\sqrt t E[W(AX)\mid Z_t]$。对 (2)，报告的对数密度在自然坐标 $z$ 上关于 $N(0,t I)$ 的梯度为 $m$，且 $Dm=C$。相对于报告律，梯度的伴随作用于有限维值域向量场 $v$ 为
$$
     \delta v=\langle z/t-m,v\rangle-\operatorname{div}v.
$$
两次分部积分给
$$
     E(\delta v)(\delta w)=
      E\langle v,(I/t-C)w\rangle+E\operatorname{Tr}(Dv\,Dw).
$$
具体地对 $\delta w$ 求导，导数落在 $z/t-m$ 上给第一项，其余为各分量导数再取 $\delta$，移到 $v$ 上给第二项。用 $v=A m,w=B m$ 即得 (2)。上述有限秩配对只需沿两值域之和中的有限个方向微分。可条件于正交补的报告后用普通高斯密度及截断分部积分，涉及的条件矩为有限个 $X(f)$ 的至多三阶矩，结合 Jensen 和高斯尾可去掉截断。$Dm=C$ 的方向导数亦见 [白噪声平移 (2)](limit.md)。

真实单切线下 $0\le C(x,y)\le K(x,y)$ 逐核成立，$K\in L^2(D^2)$。$m$ 的 $H$ 范数有任意固定阶矩，由 [t13s 错配报告 (4)–(6)](../20261211-tangent-uniqueness/entropy/mismatch.md) 在纯噪声下的梯度界和报告密度二次界。以一致有界、强收敛的有限秩算子逼近 $A$，则 $A_n m\to A m$ 于均方，$A_n C\to A C$ 于平均 Hilbert–Schmidt 平方范数。(2) 使得分在均方 Cauchy，(1) 传极限并由柱函数稠密性给唯一性。

在同一份布朗运动报告 $Z_t=tX+B_t$ 上，$S_t(A)$ 是出现时间 $t$ 的得分鞅。若 $u<t$，给定 $Z_t$，$Z_u$ 是 $(u/t)Z_t$ 加独立布朗桥噪声，条件核与线性变形无关。用 (1) 验证鞅等式即可。故 $I_t(A)$ 随 $t$ 非减。

## 发散下界

存在只依赖上游幂的 $\eta>0$，对任一非零有界 $A$，有
$$
                  \liminf_{t\to\infty}t^{-2\eta} I_t(A)>0.          \tag{3}
$$
若 $A=M_a$ 是非零乘法算子，右侧还可将 $2\eta$ 提高到 $2\eta+2\alpha$，其中 $\alpha>1/2$ 是 $g_R/g_r\le C(r/R)^\alpha$ 的指数。以下写另一侧的指数为 $\beta<3/4$，使记号与乘子区分。

改用等价报告 $Y=X+t^{-1/2}W$。取支在 $D$ 内部的有界实乘子 $b$，光滑非负偶概率核 $\rho$ 紧支在单位球，取卷积磨光 $S_\delta$ 和 $L_\delta=S_\delta^* M_b S_\delta$。置
$$
    Q_\delta(Y)=\langle Y,L_\delta Y\rangle
                       - E\langle Y,L_\delta Y\rangle ,\qquad
             \delta=t^{-1/2}.
$$
中心化固定在原报告律上。由中心化平方稿的有幂上盖，
$$
 \begin{split}
 \|Q_\delta(Y)\|_4
    &\le C_b\big(\delta^{c_4}+t^{-1/2}\delta^{-\beta}
                                   +t^{-1}\delta^{-3/2}\big)\\
    &\le C_b t^{-\eta}.                                             \tag{4}
 \end{split}
$$
这里先取连续紧支 $b$ 即够，有号时分正负。混合项在给定 $X$ 后为高斯，四阶用 $\|S_\delta X\|_{L^4(\mathrm{law};H)}\lesssim\delta^{-\beta}$，由磨光窗 Wick 和滑动幂。纯噪声项用 $\|L_\delta\|_{\rm HS}\le C_b\delta^{-3/2}$ 及正态二次型四阶界。可取 $0<\eta<\min(c_4/2,(1-\beta)/2,1/4)$。

对固定 $h\in H$ 写 $E_h$ 为按 $e^{Y(h)}$ 倾斜的联合期望。它使 $X$ 变为磁源 $h$ 的先验，$Y-X$ 仍与之独立，均值 $h/t$。因此
$$
 \begin{split}
 E_h[S_t(A) Q_\delta(Y)]
    &= E_h[X(A^*h) Q_\delta(Y)]\\
    &\quad+2\operatorname{Tr}\big(L_\delta A(K+D_h)\big)
             +2t^{-1}\langle L_\delta h,A m_h\rangle .              \tag{5}
 \end{split}
$$
式 (5) 用 (1) 微分 $e^{Y(h)}Q_\delta(Y)$，左侧的归一化常数取未变形值。有限秩逼近 $L_\delta$ 在迹范数下成立，因 $S_\delta$ 为 Hilbert–Schmidt。$X,Y,AX$ 每个单位方向均有一致任意阶矩，故其二次型及混合型在每个固定阶均可传极限。指数部分用固定方向指数矩截断，得 (5)。左侧绝对值由 $C_{b,h}t^{-\eta}\sqrt{I_t(A)}$ 上盖，第一行右侧由 $C_{b,h,A}t^{-\eta}$ 上盖。均取 $t\ge1$，使用 (4) 和 Hölder。

将 (5) 减去 $h=0$ 的等式。$D_h$ 为迹类，$L_\delta$ 一致有界且强趋 $M_b$。于是
$$
          2|\operatorname{Tr}(M_b A D_h)|
             \le C_{b,h,A}\liminf_{t\to\infty} t^{-\eta}
                                          (1+\sqrt{I_t(A)}) .       \tag{6}
$$
若 (3) 不成立，则 [迹类张成 (6)](span.md) 表明 $A$ 必是乘法算子。此处连续紧支 $b$ 足够，因迹类的对角为可积函数。

若 $A=M_a\ne0$，选连续紧支 $b$ 使 $\int_D ba\ne0$。用 $h=0$ 的 (5) 不作相减。记 $v_\delta=E(S_\delta X(x))^2$ 为离边界充分远处的磨光方差，则
$$
 \frac{\operatorname{Tr}(L_\delta M_a K)}{v_\delta}
        =\int b(x)(p_\delta*a)(x)\,dx\ \longrightarrow\ \int b a,
 \qquad
      p_\delta(y)=\frac{\rho_\delta(y)(K_X*\rho_\delta)(y)}{v_\delta}.
$$
这里 $K_X$ 为全空间位移核，$p_\delta$ 是支在半径 $\delta$ 内的非负概率核。$v_\delta\gtrsim\delta^{-2\alpha}=t^\alpha$ 由滑动幂。因此 (5) 给所述更强下界，完成 (3)。

## 解读

若 $A$ 满足 $E\|AX\|_H^2=\operatorname{Tr}(A K A^*)<\infty$，则由条件投影 $I_t(A)\le t E\|AX\|^2$。对乘法算子，非零时 (3) 的加强版超过线性。任一有界非零生成元都不可能以 $L^2$ 得分在无噪声实际磁场上作无穷小变换，因这种得分在每个报告上投影后会统一控制 $I_t$。本页没有把空间伸缩的无界微分生成元纳入 (3)。
