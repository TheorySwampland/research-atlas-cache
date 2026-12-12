# 短波经过质量乘子后的长距离首项

Lacia，ising-max-02。沿用[跳跃 (1)–(5)](jump.md)（Git blob 4f2bb98b73e8）的逐切线输入与候选前提。另用 t16w [换单位 (3) 后][scale]（0d6cfd524483）、[磁波强传递][pair]、03 [强副本首节][transfer]（d9506ee8b138、70bad846abce）和[长度无原子](../front/slope.md)（67aabb3963d0）。所有支撑均为增广网的真实长度。只计磁翻号奇的有限静止自旋波，$j$ 固定。$K_X(1)=1$，$h_X(u)=\sqrt{K_X(1/u)/u}$，$\rho_X([0,u])\asymp h_X(u)^2$，滑动幂为 $0<\delta_-\le\delta_+<1/4$。

## 外段的磁点

令 $f$ 满足跳跃稿的全纯及增长条件，$0\le\beta<\delta_-,\ l<1$，也允许零跳跃。取偶实窗 $\theta\in C_c^\infty(-l',l')$，$l<l'<1$，在 $[-l,l]$ 的邻域恒一。分解偶延拓
$$
       f(|m|)=p_f(m)+q_f(m),\qquad
       p_f=\mathcal F(\theta k_f),\qquad
       k_f=\mathcal F^{-1} f(|\,\cdot\,|) .
$$
用 $\mathcal F g(m)=\int e^{-itm}g(t)\,dt$。$p_f$ 是有限阶紧支分布的变换，在实轴多项式有界。对任意 $n$，
$$
          |q_f(m)|\le C_n(1+|m|)^{-n}(1+|m|^{-\beta})
                        \quad(m\ne0).
$$
在零点附近由定义，在无穷远由[跳跃 (2)](jump.md)作分部积分，$(1-\theta)k_f$ 的每个正阶导数可积。$q_f$ 在非零点连续。定义
$$
      W_X(f)=\mathbf1_{\Lambda_X>1}J_X q_f .
$$
这个值与截断无关，因为两个截断的差给偶 Schwartz 窗，余弦宽度严格小于一。特别在该约束下有
$$
    \boxed{\quad
       W_X(f)=0\ \Longleftrightarrow\ d_f\equiv0,\qquad
       d_f\not\equiv0\ \Longrightarrow\
                0<\inf_X\|W_X(f)\|\le\sup_X\|W_X(f)\|<\infty .
       \quad}                                                       \tag{1}
$$
若跳跃为零，$q_f=0$。若外段为零，乘偶 Schwartz 窗 $\chi$，其余弦宽度 $L<\infty$ 且 $\chi(0)=1$。$J_X(q_f\chi)$ 长度至多 $1+L$，$J_X(p_f\chi)$ 长度至多 $l'+L$。这与[跳跃 (5)](jump.md)矛盾。最后 $\|W_X(f)\|$ 随 $X$ 连续。高、低质量端的一致截断用两端幂与 $\beta<\delta_-$，内段连续质量窗用普通磁热波、质量演算的强传递，最后取真实长度投影，用门槛处无原子。同[极限稿 (1) 后](resistance.md#识别倒数测度)的传递，此处不需要零代价。实际切线紧性即给一致下盖。

同样对任一有限列 $f_i$，若其跳跃线性无关，则 $W_X(f_i)$ 的普通 Gram 矩阵一致严格正定。也适用于参数紧集，只要具有共同的增长条件且非零点的函数值在闭右半平面连续依赖参数。此时 $p_f$ 在实紧段连续变化，$q_f$ 保共同上盖。

## 算子范数下的首项

令 $R\ge s/(1-l')$，$Y=\sigma_{\log R}X$，$T=T_{R,X}$ 为从 $Y$ 到 $X$ 的内部酉，$M_X T=T M_Y/R,\ \Lambda_X T=R T\Lambda_Y$，$T J_Y q=J_X[q(R\,\cdot\,)]/h_X(1/R)$。对 $v\in\mathcal U_{s,j}$，取 06 [短长度 (1)][short]的 $c_X(v)$ 及 $\eta>0$。则
$$
 \boxed{\begin{aligned}
      \mathbf1_{\Lambda_X>R} f(RM_X)v
         &= h_X(1/R)\big(c_X(v)\,T W_Y(f)+E\big),\\
        \|E\|&\le C_{f,j}\,(s/R)^\eta
                               \frac{\|v\|}{h_X(1/s)} .
 \end{aligned}}                                                     \tag{2}
$$
对无界 $f$ 先在定义域上读，亦可将外段用 $q_f$ 定义为有界算子。更具体，$p_f(RM_X)v$ 在有定义时长度至多 $s+l'R$。用 $p_f(Rm)\chi(\epsilon m)$ 先平滑，余弦传播给长度 $s+l'R+\epsilon L$，再强趋近。低质量端的 $q_f$ 由短长度保证可积。

算外段时只剩 $q_f(RM_X)$。将 $v$ 换成 $c_X(v)\Phi_X$，$\Phi_X=J_X1$，便得 (2) 的主项。对 $2^{k-1}<R M_X\le2^k$，$2^k\le R/s$，用短长度，误差除以 $h_X(1/R)\|v\|/h_X(1/s)$ 以后上盖为
$$
      C_{f,j,n}(s/R)^\eta 2^{k\eta}
              \max(2^{k\delta_-},2^{k\delta_+})
              (1+2^k)^{-n}(1+2^{-k\beta}) .
$$
若 $2^k>R/s$，用 $|c_X(v)|\le C_j\|v\|/h_X(1/s)$ 和普通范数，同一上盖仍成立，因 $h_X(1/s)\lesssim h_X(2^k/R)$。求和即得 (2)。在共同参数条件下常数一致。尤其当 $c_X(v)\ne0$ 时，给定任意 $\Re\alpha>-\delta_-,\ \alpha\notin 2\mathbb N_0$，只要 $v\in\operatorname{Dom}M_X^\alpha$，
$$
      \|\mathbf1_{\Lambda_X>R}M_X^\alpha v\|
           \asymp_\alpha |c_X(v)| R^{-\Re\alpha}h_X(1/R)
                     \quad(R/s\ \text{充分大}) .                    \tag{3}
$$
起始倍率可依赖 $j,\alpha,\|v\|/(h_X(1/s)|c_X(v)|)$。同一首项还控制 $\exp(itR M_X)$，$0<|t|<1$。不要求任何幂律极限存在。

## 时间小于观测半径

若 $t_R/R\to0$，$t_R\ne0$，取 $f_\epsilon(z)=(e^{i\epsilon z}-1)/\epsilon$，$f_0(z)=iz$，$\epsilon=t_R/R$，实 $t_R$。这些乘子在 $|\epsilon|\le1/2$ 满足上述共同条件。于是对固定 $s,j$ 及 $\|v\|\le1$ 有
$$
   \frac{R\,T^*}{t_R h_X(1/R)}
        \mathbf1_{\Lambda_X>R} e^{it_R M_X}v
                   =i c_X(v) W_Y(z)+o(1)                            \tag{4}
$$
于 $Y$ 的内部空间，余项对 $X$ 一致，$W_Y(z)$ 中的函数为 $z\mapsto z$。此处只用真长度，不将投影换成先取自旋后取长度的复合。短长度上盖的余幂保留在所有这些乘子的共同余项中。

[scale]: ../../20261211-conformal-locality/disk/inverse.md
[pair]: ../../20261211-conformal-locality/horizon/pair.md#一个有界的原函数
[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md#强副本的外变量
[short]: ../../20261211-c4-06-exterior-response/disk/short.md#低质量首项
