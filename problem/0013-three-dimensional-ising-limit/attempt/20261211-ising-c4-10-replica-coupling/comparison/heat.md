# 最小二次通量的精度微分

本页先给有限表恒等式，后将[原格幂门槛](grid.md)变成一个对数时间区间内的方差检验。只对最小范数的梯度作加权，不要求整个后验协方差算子的上界小于噪声方差。该加权估计待证。

## 共同细格的坐标

令 $U$ 为有限值实向量，$F$ 是中心化平方可积变量。只需要 $E[F\mid U]$，在有限表上有界。对 $s>0$，取 $Y_s=U+\sqrt s Z$，$Z$ 是独立标准高斯。写
$$
 p_s(y)\,dy=\Pr(Y_s\in dy),\qquad q_s(y)\,dy=E[F\,\mathbf1_{Y_s\in dy}],
 \qquad m_s=q_s/p_s,\qquad C_s=\operatorname{Cov}(U\mid Y_s).
$$
令 $u_s$ 解
$$
       -\operatorname{div}(p_s\nabla u_s)=q_s,
               \qquad \int p_s u_s=0 .
$$
写 $b_s=\nabla u_s$，$A_s=E|b_s(Y_s)|^2$，$M_s=E m_s(Y_s)^2$。$b_s$ 是[二次通量公式 (4)](grid.md)在欧氏正交坐标中的唯一最小范数通量。有限表内有
$$
 \boxed{\begin{aligned}
   -\partial_s A_s&=E\|\nabla^2u_s(Y_s)\|_{\rm HS}^2,\\
   -s\partial_s A_s&=s M_s-A_s+s^{-1} E[b_s^\mathsf T C_s b_s].
 \end{aligned}}                                                     \tag{1}
$$
右侧 $b_s,C_s$ 均在 $Y_s$ 处取值。

### 计算

$p_s,q_s$ 同时解热方程，扩散系数 $1/2$。对 $A_s=2\int q_su_s-\int p_s|\nabla u_s|^2$ 求导，$\partial_s u_s$ 项由方程相消。故
$$
     \partial_s A_s=\int q_s\Delta u_s
                      -\tfrac12\int p_s\Delta|\nabla u_s|^2
                  =-\int p_s\|\nabla^2u_s\|_{\rm HS}^2 .
$$
再对 $m_s=-\Delta u_s-\nabla\log p_s\cdot\nabla u_s$ 的平方作两次分部积分，得到
$$
    M_s=E\|\nabla^2u_s\|_{\rm HS}^2
                            -E[b_s^\mathsf T(\nabla^2\log p_s)b_s].
$$
有限表直接微分给 $\nabla^2\log p_s=-I/s+C_s/s^2$，证 (1)。

### 存在与微分的核对

对有限个高斯中心，以下常数只在 $s$ 的紧正区间上要求一致，可依赖整张有限表。取 $r_s=\sqrt{p_s}$，写 $v_s=r_s u_s$。二次型在 Lebesgue 空间中为
$$
 Q_s(v)=\int\left|\nabla v-v\nabla\log r_s\right|^2
       =\int(|\nabla v|^2+V_s|v|^2),\quad
 V_s=|\nabla\log r_s|^2+\Delta\log r_s .
$$
$V_s=|y|^2/(4s^2)+O(1+|y|)$，$|\partial_s V_s|\le C(1+|y|^2)$，因为 $\nabla\log p_s=(E[U\mid Y_s=y]-y)/s$，后验有限和中的共同二次指数可约去。共同型域为 $\mathcal V=\{v\in H^1:|y|v\in L^2\}$。$Q_s+|\langle r_s,\cdot\rangle|^2$ 在此空间一致强制。否则取单位范数反例，抽取 $s$ 收敛及 $v$ 弱收敛子列。内球紧嵌入及 $|y|v$ 的尾控制给强二次收敛。极限既是 $r_s$ 的倍数又与它正交，故为零，再用势的二次下盖得到矛盾。

右端 $q_s/r_s$ 与 $r_s$ 正交，故加秩一项后解弱方程给唯一的 $v_s$。由强制性，$v_s$ 在 $\mathcal V$ 连续可微。具体地，先对两个弱方程相减，使用上面的势导数上界给局部 Lipschitz。再作差商，势导数乘固定 $v$ 在 $\mathcal V^*$ 中的收敛由 $|\partial_s V_s|\le C(1+|y|^2)$ 与支配收敛给出。其余各项只涉及具有高斯尾的显式函数。这个证明只需乘固定 $v$ 的强导数。

为核对无穷远分部积分，可先用有界光滑截断的 $(1+|y|^2)^{m/2}$ 作乘子 $w$。测试弱方程的 $w^2v_s$ 得
$$
     Q_s(wv_s)=\langle w^2 v_s,q_s/r_s\rangle+\int |\nabla w|^2v_s^2 .
$$
截断可使 $|\nabla w|\le C_m(1+|y|)^{m-1}$，逐次用二次下盖即得 $v_s$ 及一阶导数的全部多项式加权二次界。由 $-\Delta v_s=q_s/r_s-V_s v_s$，对加权的 $v_s$ 用 Fourier 变换得同样的二阶界，再微分一次得三阶界。各势导数至多多项式增长。于是 $r_s\nabla^j u_s$ 对 $0\le j\le3$ 有相同界，$r_s\partial_s u_s=\partial_s v_s-(\partial_s\log r_s)v_s$ 也有一次空间弱导数平方可积。先在 $v_s$ 的型上求导再代回 $u_s$，或用光滑紧支截断逼近，都得到以上计算。

## 统一的起点

在[原格幂门槛](grid.md)中，对有限个物理粗胞的并 $K$，以体积 $S^{-3}$ 的细胞归一指标作正交基，$U$ 为 $X-Y$ 的**全部细坐标**，$F$ 保持原定义。区域含在固定有界盒内。欧氏梯度范数限制到粗胞平均的函数正好给该稿 (1) 的分母，因为
$$
           d_j=v^{-1} S^{-3/2}\sum_{i\subset j} (Y_s)_i ,
              \qquad v=R^{-3}.
$$
故 $A_{1/t}\ge\mathscr C(R,k,t;K)^2$。不能在下述估计中先把细格平均，因为平均以后的平方不再是确定数。

存在只依赖固定盒的 $s_0\ge1$，使 $A_{s_0}\le C_{s_0}$ 一致于 $R,k$。给定 $Y_s$ 后，原自旋只承受两层的实场和非负键 $s^{-1}\langle X,Y\rangle$。任意实场协方差由撤场后的二点逐项上盖，因此对任意欧氏单位方向 $l$，
$$
   l^\mathsf T C_s l\le
    \frac{E[(|l|\cdot(X+Y))^2 e^{\langle X,Y\rangle/s}]}
                              {E e^{\langle X,Y\rangle/s}}
                          \le C .
$$
此处 $X,Y$ 在指数和内积中用确定的细坐标，期望指独立原先验。分母至少一，分子用 Cauchy、Wick、有限盒二点行和及[双层接触配分上盖](../../20261211-tangent-uniqueness/entropy/mismatch.md)在 $s\ge1$ 一致有界。于是取 $s_0\ge2C$ 时 $M_{s_0}\ge A_{s_0}/(2s_0)$，又 $M_{s_0}\le E F^2=2$。

## 必须付出的后验方差

若 $A_s=0$ 在某一正 $s$ 成立，则 $q_s=0$，高斯卷积的单射性使一切 $A_s$ 都为零。否则取 $s=s_0 e^{-w}$，定义
$$
          B(w)=\frac{E[b_s^\mathsf T C_s b_s]}{s A_s} .
$$
(1) 成为 $\partial_w A_s=(B(w)-1)A_s+sM_s$。对 $t=R^{3-2a}$ 与 $L=\log(s_0t)$ 积分，得
$$
          A_{1/t}\le (A_{s_0}+2s_0)
                 \exp\left(\sup_{0\le l\le L}
                                  \int_l^L (B(w)-1)\,dw\right).
$$
因此在[原格幂门槛 (2)](grid.md)的失配情形，对于该稿给的固定盒有
$$
  \boxed{\qquad
      \sup_{0\le l\le L}\int_l^L (B(w)-1)\,dw
                   \ge 2\eta_*\log R-C_\delta .\qquad}            \tag{2}
$$
这只检验一个方向，方向本身是报告的函数。对**确定**方向，由直接用报告估计 $U$ 可知 $E C_s\preceq s I$，但这并未给 $B(w)\le1$。若能对每个固定盒，在一列 $R\to\infty$ 上一致于 $k$ 将 (2) 左侧上盖于 $o(\log R)$，即可推出 C。这项上盖仍待证。
