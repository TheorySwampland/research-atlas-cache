# 球面等距方向在首态加权面律上的读数

本端 ising-c4-07，Lacia。采用[伸缩读数 (3)–(9)](dilation.md)、[高度导数 (1)](height.md)、[水平推进 (1)–(3)](horizontal.md)、t16v [仿射推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、t16x [磁面 Möbius 导子](../../20261211-ising-kac-fold/generator/commutator.md)及各自候选输入。用双线性配对 $(U,Z)=E[UZ]$。$B=L_{1+|y|^2}$，$Bv=\lambda v$，$H=B-\lambda$，$b=(A-a)v$，$a=(v,Av)$。实反对称平移导数 $\partial_i$ 的约定为将支撑往正向平移。

## 结论

对任意光滑紧支实面窗 $f$，$E_s=\exp(i P_s\xi(f))$，$E=E_0$。定义磁面导子
$$
       \mathsf D_X E
          = i E\left[\xi(-\operatorname{div}(X f))
                  + V\left(\tfrac12(\operatorname{div}X) f\right)\right].
$$
$X$ 为实平面 Möbius 速度，$V$ 为 t16x [逐槽速度 (1)](../../20261211-ising-kac-fold/generator/velocity.md)。记
$$
       X_0(y)=y,\qquad
       Y_i(y)=2 y_i y-(1+|y|^2)e_i,\qquad
       Z_i(y)=2y_i y+(1-|y|^2)e_i,\qquad i=1,2 .
$$

有直接的逐高度极限

$$
 \boxed{\begin{aligned}
  \lim_{s\downarrow0}\tfrac12 (H P_s E,b)
                           &=(v,\mathsf D_{X_0}E),\\
  \lim_{s\downarrow0}(H P_s E,J_i v)
                           &=(v,\mathsf D_{Y_i}E),\\
  \lim_{s\downarrow0}\big[(H P_s E,J_i v)-2(P_s E,\partial_i v)\big]
                           &=(v,\mathsf D_{Z_i}E).
 \end{aligned}}                                                      \tag{1}
$$

$P_s E$ 换为 $E_s$ 仍成立。特别若 $H b=2b$ 则 $v$ 在 $\mathsf D_{X_0}$ 的伴随域且 $\mathsf D_{X_0}^* v=b$。若 $J_i v=\partial_i v$ 则

$$
             \boxed{\qquad (v,\mathsf D_{Z_i} E)=0 .\qquad}        \tag{2}
$$

因为平移本征式给 $H \partial_i v=2J_i v$，见 t16y [三方向 (4)](../../20261211-scale-rigidity/sphere/trace.md)。这是一项球面旋转对有号面律 $v\,d\pi$ 的弱不变性，测试只涉及原始面磁场。具体地，在球面坐标 $n=(2y_1,2y_2,1-|y|^2)/(1+|y|^2)$，有 $D n(y)[Z_i(y)]=2(n_3 e_i-n_i e_3)$，为旋转速度。由平面转动直接有第三个同类等式。用任意中心 $x$ 和半径 $r$ 换元，(2) 左边改为相应首态和速度 $2(y_i-x_i)(y-x)+(r^2-|y-x|^2)e_i$，只差非零常数倍。

这里没有预设磁面导子生成真正的酉群，也没有用 (2) 断言 $H J_i v$ 是二次向量。式 (1) 在全部原始面磁指数上取样，所示配对未直接给出全 $B$ 型域的稠密测试。

## 伸缩方向

记 $X_s(f)=P_s\xi(f)$，$U_s=i E_s v$。由[伸缩读数 (4)–(7)](dilation.md)，
$$
     (H E_s,b)=(R_f(s),A U_s)+(R_f'(s),U_s),\qquad
       R_f(s)=B X_s(f)-A X_s(w f),\quad w(y)=1+|y|^2 .
$$
第一项趋零，第二项由[高度导数 (1)](height.md)和 $U_s\to i E v$ 得两倍所需极限。这一步去掉了时间平均。[伸缩读数 (9)](dilation.md)给 $P_s E-E_s$ 在 $B$ 型域趋零，$b$ 在该型域，得 (1) 首行。

## 有号推进方向

记
$$
      \mathcal C_i(U,Z)=(BU,J_i Z)-(J_i U,BZ).
$$
正高度固定时，有
$$
               (H E_s,J_i v)=\mathcal C_i(E_s,v)
                                    =\mathcal C_i(X_s(f),U_s).
                                                                    \tag{3}
$$

首步是自伴和本征式。次步用[水平推进 (2)](horizontal.md)的反对称差，说明在这里两端的合法性。先用封顶速度、仿射速度截断后按该稿的次序传递。待传配对是任意两个 $D E_s,D v,D X_s(f),D U_s$ 中所需的配对。这些标量向量均在 $\operatorname{Dom}B$，见[伸缩读数 (4) 前](dilation.md)，故可用 t16v [强封顶 (1)](../../20261211-tangent-uniqueness/shell/stationary/cap.md)。固定仿射截断时只需该稿 (2) 的同一型上盖，因为仿射权在固定片外为零，和二次权的混合系数在提出两份根号后至多按固定倍的两半径比增长。其余位置在两半径可比时只需到距离一次。解除仿射截断时两份输入中一份是 $E_s$ 或 $X_s(f)$，其梯度在全平面有固定的确定上盖，并满足[水平推进 (3)](horizontal.md)的远环衰减，常数可依赖 $s$。确实由[通量 (5)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)的远环证明有加权质量各阶范数的严格衰减。故按该稿 (3) 后各档费用，右侧的合并差绝对可积，公式为
$$
       \mathcal C_i(U,Z)
          = \int k(y,z)(w_z y_i-w_y z_i)
                (D_y U D_z Z-D_z U D_y Z)\,d\nu .
$$
于是 $D U_s=i E_s D v-v E_s D X_s(f)$ 的第二项又在反对称差中相消，证 (3)。

由刚体推进，
$$
      J_i X_s(f)=A X_s(y_i f)+ s\partial_i X_s(f),\qquad
                      J_i A=A J_i-\partial_i
$$
在这里使用的光滑正高度磁窗上成立。将 $B X_s(f)=A X_s(w f)+R_f(s)$ 代入 (3)，得到

$$
 \begin{aligned}
 \mathcal C_i(X_s(f),U_s)
    &=(R_f(s),J_i U_s) - s(\partial_i X_s(f),B U_s)\\
    &\quad+\left(R_{y_i f}'(s)-\partial_i X_s(wf)
                             +s A\partial_i X_s(wf),U_s\right).
 \end{aligned}                                                      \tag{4}
$$

确实 $J_i A X_s(w f)=A^2 X_s(y_i w f)+s A\partial_i X_s(w f)-\partial_i X_s(w f)$，而 $B A X_s(y_i f)=A^2 X_s(w y_i f)-R_{y_i f}'(s)$。不需要 $J_i R_f(s)$ 存在。

对第一行，只需 $s(\|J_i U_s\|+\|B U_s\|)\to0$。说明后者的上盖。由[伸缩读数 (5)](dilation.md)及 $\|A X_s(w f)\|\le C_f s^{-\beta}$ 得 $\|B X_s(f)\|=O_f(s^{-\beta})$。$w$ 加权后的 $\int w|D X_s|^2 dM$ 各固定阶范数仍为 $O_{f,j}(s^{1-2\beta})$，在固定紧区由该稿 (7)，无穷远按该稿 (9) 证明内的 $g(s)(s/R)^p b_R$ 逐环求和。混合项 $\int w D X_s D v\,dM$ 二次范数至多 $C_f s^{1/2-\beta}$，在紧区同 (7)，远处用[水平推进 (3)](horizontal.md)与各环的前述上盖。因此按乘积链式法则，$\|B U_s\|=O_f(s^{-\beta})$。$J_i$ 的上盖由二次位置图的相对有界性即可。第二行的末项按水平窗求导后仍有 $s^{1-\beta}$ 上盖。

现在用 (1) 的高度导数输入于 (4)。余下的速度正是 $2 y_i X_0-w e_i$，散度的一半为 $2 y_i$。故
$$
          \lim_{s\downarrow0}(H E_s,J_i v)=(v,\mathsf D_{Y_i}E).
$$
由[水平半阶 (1)](horizontal.md)，$J_i v$ 在 $B$ 型域，故按 (9) 可换回 $P_s E$。最后 $Z_i=Y_i+2e_i$，常速度 $\mathsf D_{e_i}$ 是平移生成元 $\partial_i$，有 $(v,\mathsf D_{e_i}E)=-(\partial_i v,E)$。证 (1) 其余两行。
