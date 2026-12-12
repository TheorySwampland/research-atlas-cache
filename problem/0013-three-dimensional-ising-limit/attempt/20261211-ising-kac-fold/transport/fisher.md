# 有限强度下的高斯线性项与迹误差

对[弱信号正核桥](score.md)作一次对真实边际 Fisher 信息的比较。以下上盖不含维数除以耦合强度的误差，因此能直接用在面迹的整张微观表上。重点是平均 Jacobian 的余项受**迹范数**控制，随机 Jacobian 的余项受 Hilbert–Schmidt 平方控制。

## 有限维命题

仍设两边 $U,V$ 中心化，负对数密度 Hessian 均在固定的 $[cI,CI]$ 内，协方差 $P,Q$ 也满足同类界。这里 $P,Q$ 只表示矩阵。写 $s_U=-\nabla\log p(U)$，$F=E s_U s_U^{\mathsf T}$，另侧为 $s_V,G$。令
$$
 E_U=F-P^{-1},\qquad E_V=G-Q^{-1},\qquad
             d_F=\operatorname{tr}(E_U+E_V).
$$
两个误差矩阵半正定。事实上 $E_U$ 恰为 $s_U-P^{-1}U$ 的协方差，由分部积分即得。

对耦合强度 $\lambda\ge1$ 记 $r=1/\lambda$，
$$
 m(u)=E[V\mid U=u],\quad J=\nabla m,\quad A=E J,\qquad
 n(v)=E[U\mid V=v],\quad K=\nabla n,\quad B=E K .
$$
前两篇中的高斯相关系数在这里不记为 $r$。令 $A_0,B_0$ 为换成同协方差高斯边际后相应的两枚常 Jacobian，由下列方程的正定解给出
$$
              A_0 P A_0+r A_0=Q,\qquad
              B_0 Q B_0+r B_0=P .
 \tag{1}
$$
有常数 $C_*$ 只依赖前述矩阵界，使
$$
 \boxed{\begin{aligned}
 \|A-A_0\|_1+\|B-B_0\|_1
      +\|E[V U^{\mathsf T}]-A_0 P\|_1 &\le C_*d_F,\\
 E\|J-A_0\|_{\rm HS}^2+E\|K-B_0\|_{\rm HS}^2&\le C_*d_F,\\
 E\|m(U)-A_0 U\|^2+E\|n(V)-B_0 V\|^2&\le C_*d_F .
 \end{aligned}}                                                     \tag{2}
$$
$\|\cdot\|_1$ 是矩阵奇异值之和。高斯线性项本身可以没有任何与维数无关的相应上盖。

## 不丢掉条件方差

由[两侧条件曲率](score.md)式 (4) 及其对一般固定曲率区间的同一证明，$J,K$ 在固定正紧区间内。分部积分与全协方差给
$$
     E[m(U)s_U^{\mathsf T}]=A,\qquad
                   E[m(U)m(U)^{\mathsf T}]=Q-rA .
$$
取 Schur 补，
$$
             AF^{-1}A+rA\preceq Q,\qquad
             BG^{-1}B+rB\preceq P .                                  \tag{3}
$$
再看给定 $U$ 后的 $V$ 条件分数。其负对数 Hessian 为 $-\nabla^2\log q(V)+\lambda K(V)$。用条件 Cramér–Rao 下盖，取逆并平均，
$$
 \boxed{\quad A^{-1}\preceq E J^{-1}\preceq B+rG,
        \qquad B^{-1}\preceq E K^{-1}\preceq A+rF .\quad}             \tag{4}
$$
第一步也可直接把 $E[(J-A)J^{-1}(J-A)]\succeq0$ 展开。此处 (3) 中的 $rA,rB$ 和 (4) 中的 $rG,rF$ 必须同时保留。

## 夹逼与迹范数

对正定 $D,E$ 定义
$$
 T_r(D,E)=D^{-1/2}
       \left[(D^{1/2}ED^{1/2}+r^2I/4)^{1/2}-(r/2)I\right]D^{-1/2}.
$$
它是 $TDT+rT=E$ 的唯一正定解。若左边至多为 $E$，同乘 $D^{1/2}$ 配方，用正平方根的算子单调性可得 $T\preceq T_r(D,E)$。由 (3)–(4)，
$$
 \big(T_r(G^{-1},P)+rG\big)^{-1}
                         \preceq A\preceq T_r(F^{-1},Q).             \tag{5}
$$
两个高斯解 $A_0=T_r(P,Q),B_0=T_r(Q,P)$ 满足
$$
             B_0=P A_0 Q^{-1}=A_0^{-1}-rQ^{-1}.
$$
后式由 (1) 直接得到，第一式的正定性可将 $Q$ 换成 $A_0 P A_0+rA_0$ 验证，代入另一方程即知确为 $B_0$。在两份高斯边际下取 $V=A_0 U+Z$，$Z$ 独立且协方差为 $rA_0$。展开联合密度的混合项正是 $\lambda\langle U,V\rangle$，故为所需高斯桥。

在所有固定正紧谱区间上，$T_r$ 对两个输入的迹范数差有一致 Lipschitz 界，$0\le r\le1$。只须用乘积的理想范数估计、逆矩阵差公式及正平方根的 Sylvester 公式
$$
 D^{1/2}-E^{1/2}=
   \int_0^\infty e^{-sD^{1/2}}(D-E)e^{-sE^{1/2}}\,ds .
$$
$F,G$ 的谱界由分部积分换成负对数 Hessian 的均值即可。因而 (5) 两端都与 $A_0$ 相差至多 $C_*d_F$ 的迹范数。夹在中间的 $A$ 也如此，例如下端到 $A$ 的差为半正定，其迹至多等于两端之差的迹。交换得 $B$ 的界。由 (4)，
$$
 0\le\operatorname{tr}(E J^{-1}-A^{-1})
       \le \operatorname{tr}(B+rG-A^{-1})\le C_*d_F .
$$
因此
$$
 E[(J-A)J^{-1}(J-A)]=A(E J^{-1}-A^{-1})A
$$
的迹有相同上盖。用 $J$ 的算子范数上界，配合 $\|A-A_0\|_{\rm HS}^2\le\|A-A_0\|_{\rm op}\|A-A_0\|_1$ 即得 (2) 的第二行。第一边际的 Poincaré 不等式给第三行，反向相同。

最后，令 $e=s_U-P^{-1}U$，则 $E[U e^{\mathsf T}]=0$，
$$
 E[V U^{\mathsf T}]-A_0P=(A-A_0)P
                -E[(m(U)-A_0U)e^{\mathsf T}]P .
$$
第二项的迹范数用秩一矩阵的迹范数及 Cauchy 上盖于 $C_*d_F$，证完 (2)。

## 面上应用

在[单直径稿](disk.md)的普通平面圆盘上，或[平面报告稿](../report.md)条件 (1) 下的测度上，统一有
$$
                         d_F\le C\epsilon^8 .                         \tag{6}
$$
具体地用该稿 (4)–(6)，信号为 $\epsilon X_R$，各曲率和 Poincaré 常数在充分小的 $\epsilon$ 上统一。后验四阶累积量的 Hilbert–Schmidt 平方和为 $O(\epsilon^8)$，由四个信号因子。两次 Poincaré 给后验协方差 $C_U$ 围绕其均值的 Hilbert–Schmidt 平方和同阶。令 $D=P-I$ 为信号协方差。后验均值项满足
$$
        0\le D-E C_U\le D^2\quad\text{逐项},\qquad
                \|D^2\|_{\rm HS}^2=O(\epsilon^8).
$$
故 $\nabla^2\log(p/\gamma_P)=C_U-D(I+D)^{-1}$ 的 Hilbert–Schmidt 平方均值同阶，$\gamma_P$ 是同协方差高斯密度。对梯度再用一次 Poincaré 即得 (6)。

这样即使 $R,S,\lambda$ 无任何相对速度限制，所有可能不具统一 Hilbert–Schmidt 上盖的线性预测误差都已在高斯解 (1) 中单列。该式仍允许两个不同的二点切线，$O(\epsilon^8)$ 也没有消去真正高阶的差。

## 单条直径的二点首项

在[单直径稿](disk.md)的固定圆盘上，取 $\mathscr A,\mathscr B$ 为两半盘，$P=I+\epsilon^2 P_2$，$Q=I+\epsilon^2 Q_2$，使 $P_2,Q_2$ 不含仪器强度。用原表上的 $U,V$ 即可。对任意两格及 $\lambda\ge1$，
$$
 \boxed{\quad
 \left|\sqrt{I_\pi(V_{\mathscr A};V_{\mathscr B}\mid U)}
       -\frac{\epsilon^2}{2\sqrt{2}}\,
               \|(P_2-Q_2)_{\mathscr A\mathscr B}\|_{\rm HS}\right|
       \le C\epsilon^2(\epsilon^2+\lambda^{-1}) .
 \quad}                                                              \tag{7}
$$
第二边给出第一边时同式。若两点在所取两列有不同极限，则一切充分小的**固定** $\epsilon$ 都有一致的正缺口。这里跨直径的平方积分有限，整个圆盘的平方积分可以发散。

先写 $a=(\sqrt{4+r^2}-r)/2$。由高斯方程 (1)，
$$
     A_0=a I+\frac{\epsilon^2}{2a+r}(Q_2-a^2 P_2)
                                      +O_{\rm HS}(\epsilon^4).
 \tag{8}
$$
确实，将前两项代入 (1)，左侧减去 $Q$ 只剩至少两枚 $P_2,Q_2$ 的乘积，外带至少 $\epsilon^4$。这些乘积由[平面四次迹界](../report.md)和 Schatten Hölder 一致有界于 Hilbert–Schmidt 范数。近似解的谱仍在固定正紧区间，故用 $T_r$ 对右侧的 Hilbert–Schmidt Lipschitz 界即可。交换得 $B_0$ 的展开。结合 (2)、(6) 及两份跨直径平方积分上盖，令
$$
        d=\tfrac12\epsilon^2\|(P_2-Q_2)_{\mathscr A\mathscr B}\|_{\rm HS}.
$$
则 $\big(E\|J_{\mathscr A\mathscr B}\|_{\rm HS}^2\big)^{1/2}$ 和 $\big(E\|K_{\mathscr A\mathscr B}\|_{\rm HS}^2\big)^{1/2}$ 与 $d$ 均只相差 $O(\epsilon^4+r\epsilon^2)$。

由[条件曲率稿](score.md)式 (4) 的原代数，$J,K\succeq lI$，其中 $l=1/(r+(1-C\epsilon^2)^{-1/2})$。故 $\pi(V\mid U)$ 的曲率下盖可取 $l\lambda$。该稿 (5) 给出 (7) 的下盖。上盖用任意曲率下盖为 $bI$ 的密度 $\rho$ 都满足
$$
 I_\rho(\mathscr A;\mathscr B)
         \le\frac{1}{2b^2}
               E_\rho\|(\nabla^2\log\rho)_{\mathscr A\mathscr B}\|_{\rm HS}^2 .
$$
事实上对 $\mathscr A$ 边际用对数 Sobolev，$\mathscr A$ 给定 $\mathscr B$ 的分数减去边际分数是联合分数在给定 $\mathscr A$ 后的中心化。再对给定 $\mathscr A$ 的 $\mathscr B$ 条件律用 Poincaré 即得。边际和条件律的曲率下盖均可取 $b$。在这里联合负对数 Hessian 为 $-\nabla^2\log q(V)+\lambda K(V)$，第一项的跨块 Hilbert–Schmidt 范数至多 $C\epsilon^2$，由逐项零场上盖。于是
$$
 \frac{l}{\sqrt{2}}\big(E\|J_{\mathscr A\mathscr B}\|_{\rm HS}^2\big)^{1/2}
 \le\sqrt{I_\pi(V_{\mathscr A};V_{\mathscr B}\mid U)}
 \le\frac{\big(E\|K_{\mathscr A\mathscr B}\|_{\rm HS}^2\big)^{1/2}
                      +C r\epsilon^2}{\sqrt{2}\,l}.
$$
这证明 (7)。若两个体二点核不同，由旋转、分离点解析性和局部可积性，其在半圆盘异侧的限制也不同，故上面的平方积分有正极限。
