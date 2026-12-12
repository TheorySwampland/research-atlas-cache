# 横调制比较中保留高法向间隙

按[相反横调制 (1)–(9)](beat.md)和 t16x [实核与二阶矩 (1)、(7)](../../20261211-ising-kac-fold/mirror/trade.md)的候选输入。令
$$
         g(r)=\sqrt{K_X(r)},\qquad m_R=R^{-1/2}g(1/R).
$$
以下 $\eta>0$ 可任意小，消矩数和输入图阶可随之变动。$K$ 仍为横向调制频率，$1\le K\le cR$，$c>0$ 固定。剖面平移荷为 $H_q$，在下文用 $q=e^{\pm iKy}$。

## 结论

有固定整数 $m,n$，$h$ 的前 $n$ 个矩为零时，
$$
    \boxed{\quad
      |\langle \xi,(A_{R,K}^+-A_{R,K}^-)\psi\rangle|
             \le C_\eta\frac{R^\eta}{K}\,g(1/R)
                                   \|E^m\xi\|\|E^m\psi\| .
     \quad}                                                         \tag{1}
$$
取 $K=R^{3/5}$，令 $C_+,C_-$ 为[相反调制 (3)](beat.md)的两侧光滑有界算子，记
$$
        z_R^{(2)}(b,Y)=ib\,\widehat h_+(b)f(Y)\frac{R^2}2\Lambda^2j_R,
           \qquad j_R=J[F(N^2/R^2)].
$$
则有
$$
    \boxed{\quad
       \left|
          \langle z_R^{(2)},C_+^* C_-\Omega\rangle
            -\langle C_-^* C_+\Omega,z_R^{(2)}\rangle
        \right|
                 \le C_\eta R^{-3/5+\eta} g(1/R).
    \quad}                                                         \tag{2}
$$
因此在 $g(1/R)$ 的下极限幂严格小于 $3/5$ 时，可在一列半径上消去未调制的二阶响应差。这个磁幂条件在原模型上未知。

## 高端的半阶

与[相反调制 (7)](beat.md#高类空转移的向量上盖)相同，先取两槽 $E\le L\le c_0R$。$H_q$ 保持 $b$，故只需从 $\Delta T$ 保留 $b\le L$ 的输出。在此部分，有
$$
 \begin{aligned}
    &\|\mathbf1_{b\le L}\Delta T\,\mathbf1_{E\le L}\|
           \le C_\eta (1+L)^m R^{-1+\eta}g(1/R),\\
    &\mathbf1_{b\le L}\Delta T\,\mathbf1_{E\le L}
       =\mathbf1_{\{b\le L,\ a\ge c_2 R^2/L\}}\Delta T\,\mathbf1_{E\le L}.
 \end{aligned}
$$
首行在该稿 (8) 后保留真实 $g(\sqrt G/R)$，按 t16x [配平](../../20261211-ising-kac-fold/mirror/trade.md#配平及可替代前提)的两幂比较，可由小纵频消矩和大端 $L$ 的多项式支付。次行由 $\alpha>0,\ -\gamma\le L$ 和 $\chi_*$ 与零有正距直接得到。伴随同理。

所以另一个槽上只需
$$
      \|\mathbf1_{a\ge c_2 R^2/L} H_q \mathbf1_{E\le L}\|
           \le C(1+L)^m K/R .
$$
确实把 $a^{1/2}$ 移到 $H_q$，用[相反调制稿真空节](beat.md#真空与两份楔)的 $1+K$ 图上盖，且 $K\ge1$。这正给 (1) 在所需块的估计。更高能量块多付 $1+L$ 的若干次幂，沿原来求和证明 (1)。

## 二阶矩的换回

[相反调制 (2)](beat.md) 中的真空矫正也可用 $C m_R/K$ 上盖。把其中 $C R^{\delta_+}$ 的质量二次上盖改为 $C m_R$，由 $\rho_X([0,R])\le C R^{-1}K_X(1/R)$ 及外带的滑动幂即可。这项已小于 (1) 的费用。取[实核与二阶矩 (1)](../../20261211-ising-kac-fold/mirror/trade.md)中 $\theta<1/4$ 任意靠近 $1/4$，总费用为
$$
          C_{\eta,\theta}
            \left[\frac{R^\eta}{K}+R^{-1/2}(K/R)^\theta\right]g(1/R).
$$
得到 (2)。

若两份测试波 $w=C_+^*C_-\Omega,C_-^*C_+\Omega$ 另有
$$
          \|\mathbf1_{b>0,\Lambda\le u}w\|\le C u^\lambda,\qquad
            \lambda>\frac{5\beta-3}4,\quad \lambda\ge0 ,
$$
则同样有严格幂衰减。取 $K=R^{\beta+\sigma}$、$0<\eta<\sigma$ 充分小，在 $\Lambda\le R^{-1+\sigma}$ 部分对二阶矩换回误差多付 $R^{-(1-\sigma)\lambda}$，补集用[实核与二阶矩 (7)](../../20261211-ising-kac-fold/mirror/trade.md)，两项的幂均可严格为负。这一小长度速度仍是附加前提。
