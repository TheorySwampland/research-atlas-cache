# 盘外磁点的复角与加权角谱

固定原题三维最近邻精确临界零场无限自由态的任一实际切线 $X$，$K_X(1)=1$，在物理单位中改变圆盘半径 $R$。采用 06 [双截锥实交 (1)][intersect]、12 [模条带 (1)–(5)][strip]、[公共倍数 (1)–(2)][multiple]和 12 [盘外点 (4)][dual]各自的上游。只要公共倍数的有界算子极限，不用无界逆的收敛。与 12 [盘内极限 (1)–(4)][limit]共用同一个物理 Hilbert 空间。

## 盘外的一个复窗

取 $u=t_{\rm phys}-x,v=t_{\rm phys}+x$，$W=\{u<0<v\}$，$D_R$ 零面圆心 $(R,0)$，半径 $R$，外正则代数。$K=K_X$，$\Delta_R$ 为其模算子。在相对圆心的位置
$$
                   (x-R,y)=(-R(p+q)/2,\ iR(p-q)/2)
$$
用 $b_R^-(p,q)$ 表 $\Delta_R^{-1/4}X(0,x,y)\Omega$ 的去窗极限和解析延拓。这里 $y$ 的号取成 12 盘内稿的相反数。负指数只用于盘外。$p,q$ 为复数，在 $\Re p>1,\Re q>1$ 的积半平面内有唯一的全纯版本。对固定 $\Re t>0,\ \Re w>1$，在有限表的 Gram 意义有
$$
 \boxed{\qquad
       b_R^-(1+t/R^2,w)\quad\longmapsto\quad
          e^{-Q_y/2}\Psi\big(u_y=i(w-1),v_y=it,x=0\big).
       \qquad}                                                      \tag{1}
$$
这里 $u_y=t_{\rm phys}-y,v_y=t_{\rm phys}+y$。$Q_y$ 是沿正 $y$ 的抛物线荷，规范和 12 相同。允许 $t,w$ 在相应开域内紧时依 $R$ 收敛。特别对实 $w>1$，
$$
 \begin{aligned}
   N_X^-(t,w)&=\lim_{R\to\infty}\|b_R^-(1+t/R^2,w)\|^2\\
     &=\boxed{\displaystyle
      \frac{2\sqrt\pi}{\sqrt{w^2-1}}\int_0^\infty
       e^{-2u\Re t}\|e^{-u\kappa/2}u_{u/(w-1)}\|^2\frac{du}{\sqrt u}},
       \qquad
       u_z=J_X[e^{-M_{\rm in}^2/(4z)}],\qquad \kappa=\Lambda^2 .
 \end{aligned}                                                       \tag{2}
$$
$J_X$ 在此表单磁嵌入，$M_{\rm in}$ 为输入质量。$u$ 在积分内表沿 $y$ 的光向动量。

## 证明

以 $U_R$ 表 12 条带稿中横向推进 $L_R$ 后的相对模乘子，$L_R$ 使 $u_y$ 除 $R$，$v_y$ 乘 $R$。中线点 $z_0=-i\pi/2$。对 $\xi$ 在 $W'$ 的 Tomita 实空间，由中线收缩的伴随式
$$
           \Delta_R^{-1/4}\xi
             =L_R^* U_R(z_0)^* L_R\Delta_W^{-1/4}\xi .
$$
确实先在 $D_R$ 的 Tomita 图核上按条带稿 (1) 测试，再按负四分之一次幂的闭性，或直接将该稿用于次序相反的两个交换子。左楔实磁点的 $-\tfrac14$ 模幂将时间换成 $-ix$、纵位置换成零、$y$ 不动。可由 02 [偏心磁点 (1)][cap]作楔反射和横向平移。故在 $q=\bar p,\Re p>1$ 上先有
$$
   L_R b_R^-(p,q)
       =U_R(z_0)^*\Psi\big(u_y=i(q-1),v_y=iR^2(p-1),x=0\big).
                                                                    \tag{3}
$$
强点极限只需先在左楔去窗再用收缩。右端在上述积半平面内全纯，实片为唯一集，给出所用延拓。12 公共倍数式 $U_R(z_0)U_R(z_0)^*\to e^{-Q_y}$ 强收敛，立即给 (1)。不要求 $U_R(z_0)^*$ 本身有强极限。

按 12 [光动量分解][corner]，(1) 中的普通点波在 $du\,dY/u$ 表示为
$$
       \sqrt{\frac{2u}{w-1}}\,
          e^{-tu-uY^2/(w-1)}\,u_{u/(w-1)} .
$$
$Q_y=u(Y^2+\kappa)$，故取平方后外部的 $Y$ 积分给
$2\sqrt{\pi u}/\sqrt{w^2-1}$，这证明 (2)。对不同的 $w_1,w_2$，允许复数，令 $a_i=w_i-1$，交叉式为
$$
 \frac{2\sqrt\pi}{\sqrt{\bar a_1+a_2+\bar a_1 a_2}}
     \int_0^\infty e^{-(\bar t_1+t_2)u}
       \left\langle e^{-u\kappa/2}u_{u/a_1},
                    e^{-u\kappa/2}u_{u/a_2}\right\rangle
                                        \frac{du}{\sqrt u}.         \tag{4}
$$
平方根从正实参数延拓。公式也可直接用 Gaussian 的 $\Re(1/a_i)>0$ 读支路。

## 真实外点的角谱

固定 $w>1$，$z=\sqrt w$，$v_R(w)$ 为相对圆心 $(-Rz,0)$ 的真实盘外点波，已取 $-\tfrac14$ 模幂。$\Pi_m$ 为绕圆心实转动的整数角频投影。则
$$
 \boxed{\quad
     \sum_{m\ge0}w^m\|\Pi_m v_R(w)\|^2\delta_{m/R^2}
          \ \longrightarrow\
       \frac{2\sqrt\pi}{\sqrt{w^2-1}}
           \|e^{-u\kappa/2}u_{u/(w-1)}\|^2\frac{du}{\sqrt u}.
      \quad}                                                        \tag{5}
$$
这里是 $[0,\infty)$ 上模糊收敛，也可用任意固定指数衰减权及其乘多项式作测试。左端的 $m=0$ 只取一次。

事实上实转角 $\phi$ 给 $p=z e^{i\phi},q=z e^{-i\phi}$，取 $|\phi|$ 小。圆盘代数及真空对旋转不变，故每一固定角频分量的 $\phi$ 依赖精确是纯相位。在 $|\Im\phi|<\log z$ 的虚轴邻域按 (3) 解析延拓各投影。关于 $y$ 的反射使两相反频率的模相等。令
$$
             p=e^{t/R^2},\qquad q=w/p,\qquad t>0 ,
$$
在 $R$ 充分大时取 $\phi=i(\log z-t/R^2)$。由 Parseval，存一份频率方向给 (5) 左端以 $e^{-2tu}$ 测试的结果，另一方向（不含零）至多 $\|v_R(w)\|^2\le K(2R(z-1))$，趋于零。由 (1) 的变参数版，左端 Laplace 变换收敛到 (2)。对每个 $t_0>0$，用 $t_0/2$ 的上盖得到以 $e^{-2t_0u}$ 加权后紧性与高端控制，再用 Laplace 唯一性得 (5)。

公式 (5) 也允许以同一角频对多份 $w_i$ 作 Gram 表，将每槽的 $w_i^{m/2}$ 放在该槽，右边取 (4) 中的密度。反射时同时交换两槽角频。若取开盘版本，可以在 06 的非例外半径上使用同一证明。任意大半径先用相邻非例外同心盘夹住，两端半径 $R'=R+o(R^{-1})$，固定同一物理外点，得到参数 $p'=Rp/R',q'=Rq/R'$。图序给 $-\tfrac14$ 模幂在外点上的范数平方随盘增大而非降，双边的 (1) 均有相同极限。此论证先给实角频投影任意有限和的夹逼，复点可用旋转 Fourier 和的系数平方求和，再取实 $t>0$。

[intersect]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[strip]: ../../20261212-ising-12-scale-flow/strip.md
[multiple]: ../../20261212-ising-12-scale-flow/cone/multiple.md
[limit]: ../../20261212-ising-12-scale-flow/limit.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[dual]: ../../20261212-ising-12-scale-flow/sphere/dual.md
[corner]: ../../20261212-ising-12-scale-flow/sphere/corner.md
