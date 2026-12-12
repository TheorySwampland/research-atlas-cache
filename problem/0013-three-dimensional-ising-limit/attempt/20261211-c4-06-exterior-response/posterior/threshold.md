# 真面法向读数通过任意低于四分之三阶的时间幂

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[固定标记窗 (1)–(11)](anchor.md)、[带切向修正的通量 (1)–(8)](compensation.md)、[有限能量 (1)–(6)](half.md)、[法向稿 (1)–(7)](normal.md)和 05 [真面链式 (1)–(2)][chain]及其候选输入。在实际切线 $X$ 上，沿用 $\mathfrak a_X(t),A,\Lambda_k,N_X,B_X$。$r=|k|>0$，$\mathfrak a$ 的指数允许依下文的 $\sigma$ 缩小。

## 结论

对每个 $0\le\sigma<3/4$，
$$
 \boxed{\begin{aligned}
      \|\Lambda_k^\sigma N_X(k)\|_k
          &=\|\Lambda_k^{1+\sigma} B_X(k)\|_k
                 \le C_\sigma r^{1+\sigma}\mathfrak a_X(1/r),\\
      \|A^\sigma N_X(f)\|_2^2
          &\le C_\sigma\int r^{2+2\sigma}
                      \mathfrak a_X(1/r)^2 |\widehat f(k)|^2
                                          \frac{d^2k}{(2\pi)^2}.
 \end{aligned}}                                                       \tag{1}
$$
这里 $f$ 可取任意 Schwartz 面窗。特别可以取 $\sigma$ 严格超过磁滑动上指数 $\beta<3/4$。对于支撑隔正距的两枚光滑紧支实面窗 $\phi,\psi$，记 $P=\xi(\phi)\xi(\psi)$。有右导数及带幂误差的展开
$$
 \boxed{\quad
    (N_X(f),e^{-hA}P)
      =(N_X(f),P)
           - h\,(A^\sigma N_X(f), A^{1-\sigma}P)
                       +O_{f,\phi,\psi}(h^{1+\eta}),\qquad
          \beta<\sigma<3/4,\quad 0<\eta<\sigma-\beta .
       \quad}                                                       \tag{2}
$$
常数项就是[线段读数 (2)](line.md)。应用中不能仅靠平面反射把右导数置零。

## 对带修正的通量取整个时间生成元

先取 $F$ 为 $(0,1)$ 的迹点，$F'$ 为其升高方向的一阶导数，均用固定分离壳代表。按[切向修正 (3) 下](compensation.md)，可把两读数的共同上盖都取为 $C\mathfrak a_X(1)$。以下单位高度的每项均隐含这一公因子。令
$$
    E(g,u;F)=\Gamma_\xi(W(g,u),F),\qquad
    W(g,u)=T_{33}(g,u)-u T_{i3}(\partial_i g,u).
$$
对紧支光滑 $g$、$0<u<c_*$，以 $W^{\rm mov}$ 表保持 $W$ 的系数不变、只移动其高度的导数，
$$
            W^{\rm mov}(g,u)=T_{i3}(\partial_i g,u)
                               -uT_{ij}(\partial_i\partial_j g,u).
$$
这区别于[切向修正 (1)](compensation.md)中系数也同时微分。由[链式 (2)][chain]，
$$
 \boxed{\quad
    A E(g,u;F)=
          -\Gamma_\xi(W^{\rm mov}(g,u),F)
          - E(g,u;F')+2M_1(W(g,u),F) .
        \quad}                                                       \tag{3}
$$
确实 $E=u_{WF}-u_Wu_F$，$A$ 对预测给整体升高的负导数，第二项的乘积法则多出 $-2M_1$，故最终为正号。固定正高度、$W$ 与 $F$ 分离，可用壳代表作预测。同步升高的预测恒等式先对所有底面有界测试按分离配对微分，导数有固定有界壳代表，故也在二次空间成立。$F'$ 只出现一次，未要求对普通面读数作底面平移微分。

写
$$
     g(z)=
     \begin{cases}
       e^{-ik\cdot z}-1+i k\cdot z,&0<r\le1,\\
       e^{-ik\cdot z},&r>1 .
     \end{cases}
$$
记 $E_u=(E(g,u;F))_k$。则对 $0<u\le c/(1+r)$，$\epsilon>0$ 任意充分小，
$$
  \boxed{\begin{aligned}
   \|\Lambda_k E_u\|_k
          &\le C_\epsilon r^{3/2-\epsilon}u^{-1+\kappa'}
                                                         &&(0<r\le1),\\
   \|\Lambda_k E_u\|_k
          &\le C_\epsilon
              \big[r^2 u^{-1/2-\epsilon}+r u^{-1+\kappa'}\big]
                                                         &&(r>1).
  \end{aligned}}                                                      \tag{4}
$$
$\kappa'>0$ 取到小于 $\kappa$ 及 $1/2-\epsilon$。下文给出每项及取域证明。

## 另外两项的估计

对于任意张量分量、半径 $R\ge1$ 的光滑环带面权 $a$，第一档允许内盘，$u<c_*$，由[法向稿 (2)](normal.md)及其远表展开，
$$
         \|(\Gamma_\xi(T_{ij}(a,u),F))_k\|_k
              \le C R^{-3/2}(u/R)^{\kappa-1}\|a\|_\infty .
                                                                    \tag{5}
$$
可缩小 $0<\kappa<1/2$。$F'$ 也有此界。$W^{\rm mov}$ 第一项在 $0<r\le1$ 时用
$$
 \sum_{R\ge1} R^{-1/2-\kappa}\min(r^2 R,r)
                                                \le C r^{3/2+\kappa}
$$
再乘 $u^{-1+\kappa}$，第二项用 $C u^\kappa r^2$。当 $r>1$，两项的费用分别为 $C r u^{-1+\kappa}$、$C r^2 u^\kappa$。这些都是二幂和。$E(g,u;F')$ 直接按[切向修正 (1)](compensation.md)先在普通二次空间、再在纤维中写成 $-L_g u_{F'}$ 加一份高度积分。积分费用由 (5) 至多 $C u^{1+\kappa}r^2$。前者按[法向稿 (4)、(6) 下](normal.md)，小频率费用 $C r^{3/2}$，大频率费用 $C r^{1-\kappa}$。当 $r>1$ 时用 $ru\le c$。最后 $M_1$ 项用[固定标记窗 (1)–(2)](anchor.md)。所以 (3) 右边在指定动量的上盖符合 (4)。

为核对取域，先以 $g\zeta_R$ 的紧支版本使用 (3)，此段的 $R$ 为外截断半径。对每个固定截断，$E$ 及 (3) 右端前两项在动量的连续版本由[法向稿 (2)](normal.md)的局部展开给出，末项用[固定标记窗 (10)](anchor.md)。所以 (3) 的逐动量版本成立。具体可对 $e^{-aA}G$ 配对，$G$ 为局部有界翻号偶的真面读数，$a>0$。物理面上的等式乘任意水平 Fourier 测试给几乎处处的等式，左右配对连续使它对每个动量成立。左边此时把 $\Lambda_p$ 送到 $e^{-a\Lambda_p}G$ 上，后者的连续配对可用时间半群多项式一致逼近。该族测试是 $\Lambda_p$ 的图核，故确有算子域等式。

送截断到无穷。右端末项按照[固定标记窗 (1)–(2)](anchor.md)强收敛。其余的 $W^{\rm mov}$、$E$ 两类项，带面权的一阶或二阶导数都按 (5) 绝对求和，包括截断导数造成的尾部。$E$ 的压力项本身允许仿射增长，其收敛以[法向稿 (4)](normal.md)及刚才的高度积分来证。截断多出的二阶导数费用至多 $C_k/R$。故可按闭图取极限，得到 (4)。上述证明亦给
$$
           \|\Lambda_k^{1/2}(E_u+(L_g u_F)_k)\|_k\le C r^2 u         \tag{6}
$$
由[切向修正 (1)、(6)–(7)](compensation.md)的梯度积分。确实 $E_u$ 有同样的局部展开和连续谱配对，故该稿的 (6) 适用于两者之和。

## 高度二幂分解

取 $1/2<\sigma<3/4$，令 $\theta=2\sigma-1\in(0,1/2)$。在 (4)、(6) 间对 $E_{u/2}-E_u$ 作谱插值，指数分别为 $\theta,1-\theta$。当 $0<r\le1$，以 $u_0=c/2$ 起算，每档费用至多
$$
               C_\epsilon\,r^{2-(1/2+\epsilon)\theta}
                               u^{1-2\theta+\kappa'\theta}.
$$
$E_{u_0}$ 自身还用[切向修正 (8)](compensation.md)和 (6) 得半阶上盖 $C r^2(1+|\log r|)^2$。故
$$
       \|\Lambda_k^\sigma (L_g u_F)_k\|_k
             \le C_\epsilon r^{2-(1/2+\epsilon)\theta}
                              (1+|\log r|)^2
                                \qquad (0<r\le1).                   \tag{7}
$$
当 $r>1$，从 $u_0=c/(2r)$ 起算。逐档费用是
$$
     C_\epsilon r^2 u^{1-(3/2+\epsilon)\theta}
             + C r^{2-\theta}u^{1-2\theta+\kappa'\theta}.
$$
首项 $E_{u_0}$ 用同一费用，因为半阶范数至多 $C r$。两段的 $u$ 指数均严格为正，求和得
$$
         \|\Lambda_k^\sigma (L_g u_F)_k\|_k
                      \le C_\epsilon r^{1+(3/2+\epsilon)\theta}
                                \qquad(r>1).                        \tag{8}
$$
在两种情形 $\Lambda_k\ge r>0$，级数按图范数收敛，(6) 给极限的识别。取 $\epsilon$ 充分小，两个严格余量为
$$
            2-(1/2+\epsilon)\theta>1+\sigma,\qquad
            1+(3/2+\epsilon)\theta<1+\sigma .
$$
这正是此处止于 $3/4$ 开端点的原因。

## 代回法向读数

恢复前面隐去的迹振幅，固定 $|k|=1$。取 $\nu>0$ 小于上面两处余量，吸收对数。按[有限能量 (3)–(4)](half.md)的换元，得到
$$
 \begin{aligned}
   \|\Lambda_k^\sigma[Y(k,t)-(\Lambda_k+t)U_{t,k}]\|_k
                   &\le C_\sigma \mathfrak a_X(t)t^{-2+\nu}
                                                         &&(t\le1),\\
   \|\Lambda_k^\sigma Y(k,t)\|_k
                   &\le C_\sigma \mathfrak a_X(t)t^{-2-\nu}
                                                         &&(t>1).
 \end{aligned}
$$
在 (7)、(8) 中用的动量是 $tk$，总因子为 $t^{-3-\sigma}$。两式在 (3) 的时间积分中再乘 $t$ 即可，只需选包络指数 $\delta<\nu$。其余两项小端有 $C\mathfrak a_X(t)t^{-\sigma}$ 上盖，由 $t^3\|\Lambda_k^{1+\sigma}U_{t,k}\|_k+t^2\|\Lambda_k^\sigma U_{t,k}\|_k$ 得到。大端 $e^t\|\Lambda_k^{1+\sigma}U_{t,k}\|_k\le C\mathfrak a_X(1)t^{-5/4+\delta/2}$ 如该稿，缩小 $\delta<\min(1/2,1-\sigma)$ 即得。按闭图和尺度换元证明 (1)。低于半阶的情况已由[有限能量 (1)](half.md)及 $\Lambda_k\ge r$ 给出。

## 高度为零的两磁窗测试

在实际平稳真面过程中，$\|\xi_h(\phi)-\xi_0(\phi)\|_2\le C_\phi h^{1-\beta}$，由 05 [标量判据 (5) 的证明][scalar]或直接用面二点的径向二次差。两份磁窗各有任意固定高阶矩一致上盖。对增量插值到略大于二的阶数，再乘另一份磁窗作 Hölder，得到
$$
           \|P(\xi_h)-P(\xi_0)\|_2
                           \le C_{\epsilon,\phi,\psi} h^{1-\beta-\epsilon}.
$$
平方为 $2\langle P,(1-e^{-hA})P\rangle$，故 $P\in\operatorname{Dom} A^a$ 对所有 $0\le a<1-\beta$。用 $|e^{-v}-1+v|\le C_\eta v^{1+\eta}$，把余项的时间幂分给 $N_X(f)$ 和 $P$，前者 $\sigma$，后者 $1+\eta-\sigma<1-\beta$，得 (2)。同一证明适用于任意有限个磁窗的积，只须把乘积增量逐个展开，再将其它有限份磁窗放入高阶空间。

**范围与版本**　(2) 在内积中只向正时间一侧展开。给出的谱积分本身没有确定一次项系数的符号，亦未得出 $N_X(f)$ 与分离磁窗的零阶配对消失。采用固定标记窗 4b3142f2f9d8、切向修正 19e907538f79、有限能量 5b404ded4fcb、法向稿 6a7b651902cc、05 链式 e628c7b563e1。

[chain]: ../../20261211-ising-c4-05/energy/chain.md
[scalar]: ../../20261211-ising-c4-05/evolution/scalar.md
