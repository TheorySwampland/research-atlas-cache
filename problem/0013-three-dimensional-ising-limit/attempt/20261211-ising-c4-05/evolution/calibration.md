# 一步物理传递与整面热浴的精确标定

**条件证明，ising-c4-05。** 用[梯度核](kernel.md)、[分块方差 (1)](block.md)、[预测两站差 (2)](hessian.md)、[整块系数 (1)](coefficient.md)及[重权局部乘子 (2)](tilt.md)。这些结果依赖上游候选稿。记号沿用[整面热浴](../layer.md)的 $T,\pi$，并写双线性型
$$
 \begin{split}
    \mathcal D(f,g)&=\langle f,g\rangle_\pi-\langle Tf,Tg\rangle_\pi,\\
    \mathcal E(f,g)&=\sum_j E_\pi\operatorname{Cov}_\pi
                                     (f,g\mid\eta_{\ne j}),\\
    \mathcal C(F,G)&=\sum_j E_\pi\big[
             \Gamma_\eta(\sigma_{u_j},F)\Gamma_\eta(\sigma_{u_j},G)\big].
 \end{split}
$$
$\eta$ 是零层记录，$u_j=(j,1)$，$\Gamma_\eta$ 是给定零层的上半空间协方差。$F,G$ 是有限支撑上半空间读数，范数至多一，支撑并集 $V$ 的直径至多 $C_0R$，高度至少 $R$。取 $f=E_\eta F$，$g=E_\eta G$。存在只依赖原格模型的 $c_D,c_E\in(0,\infty)$ 和 $\delta>0$，使
$$
 \boxed{\quad
 \begin{aligned}
       \mathcal D(f,g)&=c_D\mathcal C(F,G)+O_{C_0}(R^{-1-\delta}),\\
       \mathcal E(f,g)&=c_E\mathcal C(F,G)+O_{C_0}(R^{-1-\delta}).
 \end{aligned}\quad}                                               \tag{1}
$$
特别地 $\mathcal D=(c_D/c_E)\mathcal E+O_{C_0}(R^{-1-\delta})$ 对这类读数成立。主项的自然量级是 $R^{-1}$，误差为绝对值界。该式没有声称两个算子的低能谱函数一致，也没有声称所有低能向量都满足此精度。

## 热浴常数

置 $t=\tanh\beta_c$，$m_j$ 为将 $u_j$ 的底面场撤为零时它的条件磁化。令 $s=\eta_j$，$J_j(F)=\Gamma_\eta(\sigma_{u_j},F)$。单站加场得到
$$
       D_j f=\frac{t(1+s t m_j)^2}
             {(1-t^2)(1-t^2m_j^2)}J_j(F)=:\kappa_j J_j(F).
$$
确实从零场根的协方差到 $J_j$ 乘 $(1-t^2)/(1+s t m_j)^2$，到 $D_j f$ 乘 $t/(1-t^2m_j^2)$。故 $\mathcal E$ 每项等于 $E_\pi[h_j J_j(F)J_j(G)]$，其中
$$
             h_j=\operatorname{Var}_\pi(\eta_j\mid\eta_{\ne j})
                                                  \kappa_j^2 .
$$
$h_j$ 有一致正上下界，且只改 $j$ 的水平 $Q_l$ 外图样时改变至多 $C l^{-\alpha}$。$m_j$ 用任意场端组赔率，条件方差则由上下两半空间配分比和面内四邻居直接算出。具体地，该站给定其余站后正负概率之比为
$$
   \exp\Big(2\beta_c\sum_{k:|k-j|_1=1}\eta_k\Big)
                   \left(\frac{1+t m_j}{1-t m_j}\right)^2 .
$$
用 $d_j=\operatorname{dist}_\infty((j,0),V)$。将 $h_j$ 截到半径 $\lfloor\sqrt{d_j}\rfloor$，用[局部乘子 (2)](tilt.md)再恢复，得
$$
     E_\pi[h_j J_j(F)J_j(G)]
        =c_E E_\pi[J_j(F)J_j(G)]+O(d_j^{-3-\epsilon}),\qquad
                  c_E=E_{\omega_2}h_0 .
$$
用 $E_\pi |J_j(F)J_j(G)|\le C d_j^{-3}$，由[整块 (3)](coefficient.md)及[平方 (1)](../second.md)。$\sum_j d_j^{-3-\epsilon}\lesssim_{C_0}R^{-1-\epsilon}$，即得 (1) 的热浴式，且 $|\mathcal C(F,G)|\lesssim_{C_0} R^{-1}$。

## 物理传递常数

在 $\eta$ 下方一格取真记录 $\xi$。则 $\mathcal D(f,g)=E_\xi\operatorname{Cov}_{\nu_\xi}(f,g)$。对每张 $\xi$ 应用[分块 (1)](block.md)，取固定 $0<\theta<\min(1,2p-2)$。由[预测两站差 (2)](hessian.md)及 Cauchy，平均误差至多 $C_{C_0} L^{-\theta/2}R^{-1}$。每个水平站 $i$ 作为块锚点的概率是 $L^{-2}$。故由[整块 (1)、(6)](coefficient.md)，对 $R\ge C L$，
$$
    |\mathcal D(f,g)-\lambda_L\mathcal C(F,G)|
       \le C_{C_0} R^{-1}\{L^{-\theta/2}+L^D R^{-\epsilon}\}.
                                                                    \tag{2}
$$
各块余项按 $d_i^{-3-\epsilon}$ 求和，所有常数除标出的 $C_0$ 外与支撑、读数、比例均无关。

为证 $\lambda_L$ 收敛，取测试 $F=G$ 为 $\sigma_{z_{2R}}/g_{2R}$ 在半宽 $\lfloor R/4\rfloor$ 的自身清洁盒壁上的条件预测。它有统一上确界，可将常数吸收到 (2)。计算 $f$ 或 $J_i(F)$ 时等于未投影的原点读数在同一位置的预测或协方差。因而
$$
 \mathcal D(f,f)=\frac{q_{4R}-q_{4R+2}}{q_{2R}}\asymp R^{-1},
      \qquad \mathcal C(F,F)\asymp R^{-1}.
$$
首式用 $T$ 的正压缩谱与滑动幂，如[平方稿 (3)](../second.md)。次式的下盖只留 $|i|\le R$，此时 $J_i(F)$ 逐底面与 $a_{u_i}^\eta(cR)$ 可比，按[平方 (5)–(6)](../second.md)。对 $L,L'$ 各用 (2)，先令 $R\to\infty$ 得
$$
       |\lambda_L-\lambda_{L'}|
                   \le C(L^{-\theta/2}+{L'}^{-\theta/2}).
$$
故 $c_D=\lim_{L\to\infty}\lambda_L$ 存在，且由同一测试的两侧界有 $0<c_D<\infty$。回到任意 $F,G$，先在 (2) 用 $c_D$ 替代 $\lambda_L$，再取 $L=\lfloor R^\tau\rfloor$，$0<\tau<\min(1,\epsilon/(D+1))$。证明 (1)。

## 一个可用于跨尺度问题的恒等式

若两读数在反射平面之上，记 $\theta_0,\theta_{-1}$ 为关于高度零和负一的镜反射。给相应整面后，上下侧独立。于是
$$
 E[F(\theta_0 G)]-E[F(\theta_{-1}G)]
  =c_D\sum_j E_\pi[J_j(F)J_j(G)]+O_{C_0}(R^{-1-\delta}).             \tag{3}
$$
这里 $F(\theta_0 G)$ 指 $F$ 与反射后 $G$ 的乘积。若将两读数同时沿法向向上平移一格，首项精确变为第二项。因此在一个长度 $O(R)$ 的平移区间求和时，误差只为 $O_{C_0}(R^{-\delta})$。这把相应法向响应的振幅标定到原模型常数。要从 (3) 推出 Comparator C，仍须选择缩放后局部核 $J_j(F)J_j(G)$ 的联合积分。平移求和本身不作此选择。
