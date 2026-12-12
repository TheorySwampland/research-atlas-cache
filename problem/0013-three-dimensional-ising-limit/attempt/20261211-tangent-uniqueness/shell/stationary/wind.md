# 在二次位置型中加入一根水平动量

固定一条实际归一切线并去掉真空，使用[推进配对 (2)][boost]、[二次图 (1)][domain]、[水平解析 (2)–(3)][profile]及各自候选前提。写 $A=D^*D,\ C=D^*|y|^2 D$，$P_i$ 为水平自伴动量，$\partial_i=iP_i$ 搬移支撑，$J_i$ 为自伴推进。$P=P_1$，$m^2=A^2-P_1^2-P_2^2$。采用 $A\ge|\mathbf P|$。$B_r=r A+C/r$ 的单位正取向非真空首态写作 $v_r$，谱点 $\lambda_r$。

## 两个实参数

对 $r>0,\,l\in\mathbb R$ 定义
$$
       H_{r,l}=C+(r^2+l^2)A-2rl P,\qquad
       e_X(r,l)= \frac1r\inf_{\|\psi\|=1} H_{r,l}[\psi].
$$
$H_{r,l}$ 先按 $B_1$ 全型域上的二次型使用。$|l|\ne r$ 时它与 $B_1$ 之型等价，$|l|=r$ 时取下半连续包络不改变下确界。令 $\Pi$ 为标记空间中到闭梯度张成的正交投影。对任意此域中 $\psi$，
$$
 \boxed{\begin{aligned}
      H_{r,l}[\psi]-r\|\psi\|^2
       &=\sum_{i=1}^2\|(1-\Pi)y_iD\psi\|^2 \\
       &\quad+\sum_{i=1}^2
          \left\| A^{-1/2}J_i\psi
              -i\big(r P_i A^{-1/2}-l\mathbf1_{i=1} A^{1/2}\big)\psi
          \right\|^2\\
       &\quad+r\left\|(1+rA)^{1/2} (m/A)\psi\right\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
故 $e_X(r,l)\ge1$，交换 $r,l>0$ 后还有 $e_X(r,l)\ge l/r$ 的下盖。这里 $A^{-1/2}J_i$ 按 $(D A^{-1/2})^*y_i D$ 在型域上延拓，$P_i A^{-1/2}$ 同理按有界比值乘 $A^{1/2}$。若用 07 [零质量排除][massless]，则 (1) 对每枚非零向量严格，未主张 $e_X(r,r)>1$。

按[推进配对][boost]及[二次图][domain]，可先用 $B_1$ 算子域中的 $\psi$，此时 $J_i\psi=D^*(y_iD\psi)$ 是二次向量，投影的范数平方恰是 $\|A^{-1/2}J_i\psi\|^2$。由实推进的 Lorentz 协变，在去真空空间
$$
                  i[J_i,P_i/A]=1-P_i^2/A^2.
$$
确实 $e^{isJ_i}$ 共轭后 $P_i/A$ 成为 $(P_i/A+\tanh s)/(1+(P_i/A)\tanh s)$，有界乘子在零处按算子范数可微。展开 (1) 第二行，实交项之和正是 $-r\langle\psi,(1+m^2/A^2)\psi\rangle$，常数 $l$ 不贡献交项。其余平方和第一行给 $C[\psi]$ 及 $(r^2+l^2)A-2rlP-r^2m^2/A$ 的型。即得 (1)。最后以算子域逼近型域，每项按前述延拓连续。

## 静态首态的试探

固定 $|l|<r$，令 $Z_l=e^{lP}v_r$。则在 $B_1$ 共同型域对偶中有
$$
 \boxed{\begin{aligned}
     (H_{r,l}-r\lambda_r) Z_l
           &=-2il(J_1+i l A-r\partial_1) Z_l,\\
     H_{r,l}[Z_l]-r\lambda_r\|Z_l\|^2
           &=2l^2\langle Z_l,A Z_l\rangle
                    -2rl\langle Z_l,P Z_l\rangle .
 \end{aligned}}                                                     \tag{2}
$$
第一行中括号为 $e^{lP}(J_1-r\partial_1)v_r$ 的弱形式。由[倾斜首态 (2) 后][tilt]同一搬移，本征方程是
$$
              (C+(r^2-l^2)A+2ilJ_1-r\lambda_r)Z_l=0.
$$
这只需实平移的共轭式及水平解析，未用纯幂。取实部自配即得 (2) 次行。

例如只在这个半径、所有水平平移 $x$ 上有 10 [同半径零阶条件][tangent]
$$
              \langle J_1 v_r-r\partial_1v_r,\tau_x v_r\rangle=0
                                                                    \tag{3}
$$
时，(2) 次行右边为零。事实上实位移先用推进共轭和平移求导，两次序相加得 $x_1 U_{rr}(x)=-2r\partial_{x_1}F_{rr}(x)$，其中 $F$ 是平移内积，$U$ 为相应物理能量配对。可只取第一轴。延至 $x_1=-2il$ 后得 $l\langle Z_l,A Z_l\rangle=r\langle Z_l,P Z_l\rangle$。因而
$$
        e_X(r,l)\le\lambda_r,\qquad
        e_X(r,l)=\lambda_r\text{ 于某个 }0<|l|<r
                     \quad\Longrightarrow\quad J_1v_r=r\partial_1v_r .
                                                                    \tag{4}
$$
取等时 $Z_l$ 在该型的底部，(2) 首行右侧为零。为恢复 $l=0$ 处的括号，可在动量紧支平滑截断测试上读出共轭式
$$
        \langle\psi,(J_1+i l A-r\partial_1)Z_l\rangle
               =\langle e^{lP}\psi,(J_1-r\partial_1)v_r\rangle .
$$
先用实平移成立的弱式，再对 $l$ 全纯延拓，第一槽的指数在复参数时取共轭，$B_1$ 型域由[水平乘子][profile]对紧支平滑动量截断稳定。此类 $\psi$ 经 $e^{lP}$ 后仍稠密，故 (4)。其反向未作假定。若每条实际切线均在半径一有 (3) 和 (4) 的等号，按[首态选择][selection]得完整 C。

## 小动量扰动

令 $r=1$，$H=(B_1-\lambda_1)|_{\{1,v_1\}^\perp}$，$a_0=\|D v_1\|^2$。由[单重及下一隙][gap]和有界型扰动，$e_X(1,l)$ 在零附近为偶实解析，且
$$
         e_X(1,l)=\lambda_1+
          l^2\left(a_0-4\|H^{-1/2}\partial_1v_1\|^2\right)+O(l^4).
                                                                    \tag{5}
$$
确实共同型域上以围住简单谱点的小圆作预解式 Neumann 级数，谱投影解析，水平反射给偶性。对本征方程求一次导数，垂直于首态的分量是 $2H^{-1}P v_1$，代回二阶即得 (5)。

若只在原点有 (3) 的一阶导数等于零，则 $\|\partial_1v_1\|^2=a_0/2$。由[角频率 (1)][angular]及平移配对，
$$
      H\partial_1v_1=2J_1v_1,\qquad
      \|H^{1/2}\partial_1v_1\|^2=a_0 .
$$
故在这一条件下 (5) 中的二次系数恰为
$$
            -\|H^{-1/2}(H-2)\partial_1 v_1\|^2 .
$$
它为零时已得首态推进等式。因此在此条件下，若推进等式失败，谱底对每个足够小的非零 $l$ 有严格二次下降。尚无排除严格下降的下盖。只用 (1) 扔掉平方时损失 $\lambda_1-1$，下篇另在 $l=r$ 处使用光向极限。

[boost]: ../ground/boost.md
[domain]: ../../harnack/rotation/radial.md
[profile]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[massless]: ../../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[tilt]: ../ground/tilt.md
[tangent]: ../../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md
[selection]: ../ground/selection.md
[gap]: ../../harnack/rotation/count.md
[angular]: ../ground/angular.md
