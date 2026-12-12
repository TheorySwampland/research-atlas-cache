# 相邻半盘的反向熵线性项

采用[二次费用](cost.md)的符号与候选前件。对两个格距和桥强度 $\lambda>0$，令 $\pi$ 为给两真实报告边际的正核缩放，$\widetilde\pi=\pi_A\otimes\pi_B$ 为按两半盘将**整对报告**独立的律，$\pi_A$ 即 $(U_A,V_A)$ 的边际。类似记 $\widetilde{\mathsf P}=\mathsf P_A\otimes\mathsf P_B$，$\widetilde{\mathsf Q}=\mathsf Q_A\otimes\mathsf Q_B$。本文计算
$$
              D_{\rm r}=D(\widetilde\pi\Vert\pi),\qquad
              D_{\rm f}=D(\pi\Vert\widetilde\pi).
$$
二者都不同于给整张一层后另一层的条件互信息。定义与[整盘费用 (1)](cost.md)互补的非负费用
$$
   \mathcal E_n^\dagger
   = E_{\widetilde{\mathsf P}}
       [\Phi(U)+\Psi(F(U))-U\cdot F(U)] ,
$$
其中 $\Phi,\Psi$ 是整盘最优映射 $T$ 的互共轭凸势与逆势，$F$ 是两半各自的最优映射直和。$F_\#\widetilde{\mathsf P}=\widetilde{\mathsf Q}$，由[费用 (3)](cost.md)的同一计算，
$$
 \frac{1}{2M_0}E_{\widetilde{\mathsf P}}\|T(U)-F(U)\|^2
   \le \mathcal E_n^\dagger
   \le\frac{1}{2m}E_{\widetilde{\mathsf P}}\|T(U)-F(U)\|^2 .
$$
这次在两半独立的第一边际上求期望。

**结论。** 沿各有切线的两格宽列，对每个固定充分小 $s>0$，同时送 $n,\lambda\to\infty$，速度任意，有
$$
 \boxed{\qquad
    D_{\rm f}/\lambda\to0,\qquad
    D_{\rm r}/\lambda\to
           \lim_n(\mathcal E_n+\mathcal E_n^\dagger)<\infty .
 \qquad}                                                          \tag{1}
$$
右侧为零当且仅当两枚切线同律。若不同，依[面矩首项](response.md)取 $k,M$，则
$$
   \lim_{s\downarrow0}s^{-2k}\lim_{n,\lambda\to\infty} D_{\rm r}/\lambda
       =\frac{\|\mathbf1_{D^k\setminus(A^k\cup B^k)}M\|^2}{k\,k!}.     \tag{2}
$$
不使用[留隙稿 (7)](../dust.md)的双向有界密度比，普通两半盘允许共边。

## 正向熵只给次线性项

仍写 $r=1/\lambda$，$m_\lambda(U)=E[V\mid U]$，$J=Dm_\lambda$，$L_\lambda$ 为同协方差高斯桥的一阶导数，满足 $L_\lambda P L_\lambda+rL_\lambda=Q$。按[数值极限 (1)–(2)](../transport/limit.md)，条件互信息 $I(V_A;V_B\mid U)$ 有界，$V\mid U$ 对同均值协方差高斯的平均相对熵趋零。由链式法则，
$$
 D_{\rm f}
    =I(U_A;U_B)+I(V_A;V_B\mid U)
         +I(V_A;U_B\mid U_A)+I(V_B;U_A\mid U_B).
$$
第一项有界，见[平面密度](../report.md)。令 $\Sigma_A=E\operatorname{Cov}(m_{\lambda,A}(U)\mid U_A)$。条件熵由高斯上盖，用协方差的 $\log\det$ 凹性，减去给定 $U$ 时相应的高斯熵，得
$$
 \begin{aligned}
 2 I(V_A;U_B\mid U_A)
   &\le \log\det(EJ_{AA}+\lambda\Sigma_A)
                         - E\log\det J_{AA}+o(1)\\
   &\le C+\log\det(I+C\lambda\Sigma_A).
 \end{aligned}
$$
第一步的 $o(1)$ 用条件高斯化及投影的数据处理。第二步用 $J$ 的统一正谱下盖，及 $\log\det(EJ_{AA})-E\log\det J_{AA}\le C E\|J-L_\lambda\|_{\rm HS}^2\le C'$，见[Fisher (2)](../transport/fisher.md)。

按第一边际的条件 Poincaré，
$$
                \Sigma_A\preceq C E[J_{AB}J_{BA}].
$$
右侧在迹范数下相对紧，见[数值极限稿 (12)](../transport/limit.md)及其后过界导数平方的强收敛。也可先固定 $A$ 上有限秩投影，用 (12) 控制 $J-L_\lambda$ 的余部，$L_\lambda$ 跨区块用确定的 Hilbert–Schmidt 收敛。于是 $\Sigma_A$ 的特征值按降序排列后尾和一致小。前 $N$ 个特征值各付 $O(\log(1+\lambda))$，余部除以 $\lambda$ 后至多为 $C$ 倍尾和，得 $I(V_A;U_B\mid U_A)=o(\lambda)$。另一项交换两半，证 (1) 的第一项。

## 全盘白化下比较产品律

以下给出共边所需的换律。把 $U$ 用 $P^{-1/2}$ 白化，记 $\mathsf P,\widetilde{\mathsf P}$ 在该坐标下对标准高斯 $\gamma$ 的密度为 $p,\tilde p$。对任意事先固定的 $q<\infty$，$s$ 充分小时，两密度在 $L^q(\gamma)$ 强收敛，有一致 $q$ 次负矩，且
$$
         \|p-1\|_q+\|\tilde p-1\|_q\le C_q s^2 .                     \tag{3}
$$
对 $p$ 使用[面矩首项](response.md)的正交展开与负矩，第一项可改进到 $O_q(s^4)$。$\widetilde{\mathsf P}$ 先用 $P^\circ$ 分块白化，两半独立，也有后一界。还要乘 $G=P^{-1/2}(P^\circ)^{1/2}$。$G-I$ 在 Hilbert–Schmidt 范数下收敛且为 $O(s^2)$，见[二次费用 (5)](cost.md)的证明。

具体地，$G_\#\gamma$ 的密度记为 $l$。令 $a_i$ 是 $GG^*$ 的特征值，$Z_i$ 为标准高斯的对应独立坐标。则
$$
 \log l=\tfrac12\sum_i(1-a_i^{-1})(Z_i^2-1)
              +\tfrac12\sum_i(1-a_i^{-1}-\log a_i).
$$
第一项的二次范数为 $O(s^2)$，第二项为 $O(s^4)$。二者均收敛，第一项用二阶 Wiener 等距，第二项将标量函数按 $GG^*-I$ 展开为从二次开始的级数，余项由统一小的算子范数控制。对任意固定 $q$，当 $s$ 小时高斯指数积分的乘积与倒数所需的矩均一致有界，因对数展开中线性项相消，余项由 $C_q\sum_i(a_i-1)^2$ 上盖。因此 $l$ 在 $L^q$ 强收敛且 $\|l-1\|_q\le C_q s^2$。对分块白化密度 $b$，最终密度为 $(b\circ G^{-1})l$。换元给
$$
 E_\gamma |(b-1)\circ G^{-1}|^q l^q
     =E_\gamma |b-1|^q l(G\cdot)^{q-1}.
$$
用更高的固定次幂和 Hölder 即得所需界，负矩同理。强收敛先对固定光滑有界柱函数验证，再按上述换元估计逼近 $b$。第二边 $Q$ 完全相同。式 (3) 也使 $\mathsf P,\widetilde{\mathsf P}$ 两向相对熵一致有界，$\mathsf Q$ 同理。

## 缩放势的差与按块的费用

写
$$
 \Phi_\lambda(u)=\lambda^{-1}\log\!\int e^{\lambda u\cdot v}\,d\beta(v),
 \qquad
 \Psi_\lambda(v)=\lambda^{-1}\log\!\int e^{\lambda u\cdot v}\,d\alpha(u),
$$
其中 $\pi=e^{\lambda u\cdot v}\alpha\otimes\beta$。两势的梯度为正反条件均值。设
$$
 \Xi_\lambda=(E_{\widetilde{\mathsf P}}-E_{\mathsf P})\Phi_\lambda
             +(E_{\widetilde{\mathsf Q}}-E_{\mathsf Q})\Psi_\lambda .
$$
由[留隙稿 (13)](../dust.md)的代数，
$$
      (D_{\rm r}+D_{\rm f})/\lambda=\Xi_\lambda+O(1/\lambda) .         \tag{4}
$$
具体地在密度对数中分别对 $\widetilde\pi,\pi$ 取期望作差，各半盘内的接触项及两个块边际对数抵消，只剩缩放势及两份单层的双向相对熵。余项一致有界来自 (3)。

在第一势中扣去 $u\cdot L_\lambda u/2$。这部分在两个期望之差中给
$$
                 \tfrac12\operatorname{tr}L_\lambda(P^\circ-P).
$$
两块都是跨区 Hilbert–Schmidt 内积，$L_\lambda$ 的跨区块与确定性解 $L$ 的相应极限一致，故这部分收敛，且可将 $L_\lambda$ 改为 $L$。第二势同理。

余下部分在白化坐标 $x$ 作高斯中心化，记为 $R_\lambda(x)$。其梯度为
$$
 \nabla R_\lambda(x)
       =P^{1/2}\left[m_\lambda(P^{1/2}x)-L_\lambda P^{1/2}x\right].
$$
这个梯度在 $L^2(\gamma;H)$ 强收敛到由两极限律确定的向量函数，且将条件均值改为 $T$，线性解改为 $L$ 时极限相同。为此逐坐标用[数值极限稿 (6) 之后](../transport/limit.md)的白化输入下依高斯概率收敛及确定性算子收敛。整向量在 $p\gamma$ 下的二次尾一致小，证明与[二次费用](cost.md)用 Poincaré 及该稿 (12) 推位移尾完全相同。范数的一致高矩来自二次矩及统一 Lipschitz 界。由 (3) 的负矩与 Hölder 可把二次尾换回 $\gamma$，得强收敛。确定性情形在每格先取足够大的 $\lambda$ 逼近，见[费用稿](cost.md)。由高斯 Poincaré，中心化的 $R_\lambda$ 本身也在 $L^2(\gamma)$ 强收敛，且同样可用确定最优势。因而
$$
 E_\gamma(\tilde p-p)R_\lambda
     \quad\text{与将两条件均值改作最优映射所得的量有相同极限}.
$$
对第二势重复，故 $\Xi_\lambda$ 与确定性版 $\Xi_\infty$ 有相同有限极限。确定性版在 $\mathsf P$ 下有 $\Phi(U)+\Psi(T(U))=U\cdot T(U)$，在 $\widetilde{\mathsf P}$ 下以 $F(U)$ 实现两边的产品边际。又 $E_{\widetilde{\mathsf P}}U\cdot F(U)-E_{\mathsf P}U\cdot T(U)=\mathcal E_n$，所以
$$
                        \Xi_\infty=\mathcal E_n+\mathcal E_n^\dagger .
$$
这证明 (1)。$\mathcal E_n$ 的极限为零时，$E_\mathsf P\|T-F\|^2\to0$。范数的高矩一致界与 (3) 把该式传到 $\widetilde{\mathsf P}$，故两项极限同时为零。再由[费用稿](cost.md)得同律刻画。

## 首次不同的阶数

在[费用稿 (2)](cost.md)所用的对角列上，记 $Z=\|T(U)-F(U)\|$。则 $\|Z\|_{L^2(\mathsf P)}=O(s^k)$，且由 Lipschitz 性和曲率下盖，$\|Z\|_{L^4(\mathsf P)}\le C$。对充分大的固定 $q$，(3) 与负矩给 $\|d\widetilde{\mathsf P}/d\mathsf P-1\|_{L^q(\mathsf P)}\le C_qs^2$。所以
$$
  \big|(E_{\widetilde{\mathsf P}}-E_\mathsf P)Z^2\big|
     \le C_q s^2\|Z\|_{L^{2q/(q-1)}(\mathsf P)}^2
     \le C'_q s^{2+2k(1-2/q)}
     =o(s^{2k})\qquad(q>2k).
$$
两份费用的上下界常数都趋于 $1/2$，故 (2) 从[二次费用首项 (2)](cost.md)乘二得到。正向熵的次线性结论不限制反向熵的这个线性系数。
