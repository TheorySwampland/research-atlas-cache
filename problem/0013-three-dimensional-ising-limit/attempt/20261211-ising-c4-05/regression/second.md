# 光向双交换差在仿射权和四次余量上的极限

**第三批，候选条件证明。** 接[远应力 Hessian (1)–(6)](hessian.md)、[平方根核 (1)–(5)](vanish.md)、[分离双交换差 (1)–(8)](defect.md)、[二阶型 (1)–(4)](jet.md)与[仿射消去 (1)–(4)](locality.md)。$u=B_\epsilon^*\psi$，$\psi$ 用[径向稿](radial.md)的双楔类，所有上游前提不变。记
$$
    P_\epsilon=P/\tau,\qquad
    P_*(f,g)=\tfrac12\langle\psi,H_{f_y g_y}\psi\rangle,\qquad
    H_q=bG_{q(0,\cdot)} .
$$
先对实测试。$P_\epsilon$ 为对称型，$P_*$ 使用横向导数 $f_y=\partial_y f$，允许常数及仿射测试。回忆 $P=\tfrac12(Q(f,g)+Q(g,f))$，$Q(g,f)=\tau^2\Re\langle L_g u,[A-n,L_f]u\rangle$。本页的局部极限不需先给出 $H$ 的二次交换关系。

## 互隔权

取[分离稿 (4)](defect.md)中尺度 $d\ge\tau$ 的两枚单位窗。对任意固定的互隔权，
$$
                     P_\epsilon(f,g)\longrightarrow0 .            \tag{1}
$$
包括同稿的常数或仿射外权，尺度这时先取固定正数。更精确地，紧支窗对有
$$
 \boxed{\quad
      |P_\epsilon(f,g)|\le C d^{-2}\sqrt\tau\,m_d(o),
           \qquad
       m_d(o)=\|(1+|Y-o|/d)^{-\ell}D u\|,\quad 1<\ell<2p-1.
 \quad}                                                            \tag{2}
$$
$o$ 为两片的共同近中心。外权时若 $d\ge1$，有
$$
                         |P_\epsilon(f,g)|\le C d^{-p}.              \tag{3}
$$
$\tau\le d\le1$ 的外权仍有固定 $d$ 逆幂的上盖。

证明按[分离稿 (5)–(6)](defect.md)分拆。取 $h$ 在 $f$ 附近为一，和 $g$ 互隔。则 $Q(g,f)/\tau$ 是三份
$\tau\Re\langle L_l u,C(j,k)u\rangle$ 的有号和，再加一份平移动量项。这里 $(l;j,k)$ 分别为
$$
                (g;f,1-h),\qquad(f;g,h),\qquad(h;g,f),
$$
$C(j,k)=[L_k,L_j]$。三份都可用[远应力 (5)](hessian.md)及其[光滑域版](vanish.md#只用能量图时)。对于外权，在第一项 $l$ 可增长一次而 $k$ 在无穷远恒定；在后两项 $j$ 可增长一次且 $l$ 紧支。按长度 $d$ 换元，三份配对各提出 $d^{-3}$，余下为单位窗的同一配对，时间取 $t=\tau/d$。一次权用关于中心的相对坐标，仿射通量的换元可先在欧氏预测上作，再取共同图。

因此对紧支窗，[平方根核 (1)](vanish.md)的局部梯度因子给
$$
       C\tau d^{-3}t^{-1}
                    \big(t\,d\,E_\pi\Gamma_{B(o,Cd)}(u)\big)^{1/2}
              \le C' d^{-2}\sqrt\tau\,m_d(o).
$$
对外权去掉局部因子，得到 $C d^{-2}$。每个固定 $d$ 的三份配对都由同稿 (2) 趋零。平移动量项用 $\tau[L_g,L_{\partial_x f}]$ 与 $u$ 的配对乘绝对常数。紧支窗用分离稿 (5) 的局部改进，得到
$$
             C\tau^{p-1}d^{-p-1}\sqrt\tau\,m_d(o).
$$
它至多为 (2) 右端，固定 $d$ 时趋零。外权时用同式去掉 $\sqrt\tau\,m_d(o)$。最后紧支情形可交换两窗使用同一计算，外权情形以分离稿 (2) 取差，两权之一为外权时仍可对 (5) 取 $w=M_0u$，得 $O(\tau^p d^{-p})$。证得 (1)–(3)。

## 四次零点

若 $W$ 符合[二阶型 (1)](jet.md)的条件，两位置位于半径 $O(R)$ 的片，$R\ge\tau$，则
$$
 \boxed{\qquad
    |P_\epsilon[W]|\le C R^{-2},\qquad
    \lim_{\epsilon\downarrow0} P_\epsilon[W]=0
                                    \quad(W\text{ 固定}).
 \qquad}                                                           \tag{4}
$$
沿用该稿的二幂距离分割。$d\ge\tau$ 用 (2)，按[分离稿 (8)](defect.md)对 $m_d$ 求平方和，故片对数只付平方根，单档费用
$$
               C d^{-2}(d/R)^4(R/d)= C(d/R)R^{-2}.
$$
固定档的极限由 (1) 得到，Fourier 分离的级数用相同估计支配。$d<\tau$ 沿用二阶型稿的上盖再除以 $\tau$，合计 $C\tau R^{-3}$。对角中心截断在每个固定的 $\tau$ 已经验证消失。这一步的单档可和性用了局部因子，若只改用全空间上盖会遗留对数次数。

## 仿射矩阵元

任意固定光滑紧支 $F$ 和仿射 $l$ 有
$$
                   P_\epsilon(l,F)\longrightarrow P_*(l,F).
                                                                    \tag{5}
$$
先看 $Q(F,l)/\tau$。由真实群关系，在光滑输入上有
$$
 \begin{aligned}
     T_1 &= b+\epsilon^2 a,\qquad T_x=\tau B_x,\\
     T_y &=\tfrac1{\sqrt2}(B_y-J)+\tfrac{\epsilon^2}{\sqrt2}(B_y+J).
 \end{aligned}
$$
末式按[共同图 (3)](lorentz.md)的两个特征方向。记 $N=(B_y-J)/\sqrt2$。它的时空速度为 $y\partial_v+u_{\rm lc}\partial_y$，$u_{\rm lc}=(s-x)/\sqrt2$ 为另一光向坐标。相位取 $au_{\rm lc}+bv-ky$，故 $[a,N]=-ik$。因 $Q(F,l)/\tau=\Re\langle T_F\psi,[a,T_l]\psi\rangle$，由 $T_F\to H_F$ 强得 $l=1,x$ 时极限为零，$l=y$ 时为
$$
              \Re\langle H_F\psi,-ik\psi\rangle
                           =\tfrac12\langle\psi,H_{F_y}\psi\rangle .
$$
末步用横向平移协变，$k=-i\partial_{Y_{\rm c}}$，$Y_{\rm c}$ 为光向横质心。只需在平移光滑的配对上微分。另一种次序与此式的差为
$\tau\Re\langle M_0 u,[L_l,L_F]u\rangle$，因 $M_0u=\tau B_\epsilon^*a\psi$，按[共同图 (4)–(5)](lorentz.md)是 $O(\tau)$。故得 (5)。

## 可比较的二阶系数

用[二阶型 (3)](jet.md)的定义分别作用于 $P_\epsilon,P_*$，记为 $\mathcal A_R^\epsilon,\mathcal A_R^*$。因 $P_*$ 取两槽各一阶横向导数后限制到同一位置，
$$
            \mathcal A_R^*(S)=\tfrac12\langle\psi,H_{S_{yy}}\psi\rangle .
$$
它在改变等于一的局部截断时不变。对于半径 $R\ge1$ 的同一类测试有
$$
 \boxed{\begin{aligned}
  \mathcal A_R^\epsilon(dh^2)
          &=P_\epsilon(h,h)-P_\epsilon(1,h^2)
                                      + O(\mathfrak b^2R^{-p}),\\
  \mathcal A_R^\epsilon(\operatorname{sym}\nabla V)
          &=\sum_i P_\epsilon(Y_i-o_i,V_i)-P_\epsilon(1,(Y-o)\cdot V)
                                      + O(\mathfrak b R^{-p}) .
 \end{aligned}}                                                     \tag{6}
$$
其中 $dh^2=\nabla h\otimes\nabla h$。两行分别假定 $h$ 的 $R$ 单位半范数至多 $\mathfrak b$，$V$ 的至多 $\mathfrak b/R$。所有 $O$ 项在每个固定输入上还都趋零。证明照[二阶型 (4)](jet.md)，改用本页 (1)、(3)–(4) 去截断及支付四次零点。截断换到固定可比尺度时若 $S$ 的半范数至多 $\mathfrak b/R^2$，则代价为 $O(\mathfrak b R^{-2})$ 且逐固定输入趋零。$P_*$ 一侧两行误差均为零，因求导后点态同一。

最后，[仿射消去 (2)](locality.md)的剩余上盖除以 $\tau$ 后仍可用。具体若 $V$ 在内片为零，第二行右边两项分别为 $O_o(\mathfrak b R^{-2})$。若 $h$ 在内片为 $c$，第一行的两项之差等于
$$
       B(h-c,h-c)/\tau + O_o\big(\mathfrak b^2 R^{-4/3}\big).
                                                                    \tag{7}
$$
这两处常数至多随 $1+|o|$ 多项式增长。半径等于一时无须内片假设，可取 $c=0$。$\tau\le R\le1$ 时仍可用某个固定逆幂上盖，同[仿射消去稿的末段](locality.md)。这里的 $O$ 项来自 $B$ 与 $P$ 的代数差，一般不能逐固定输入删掉。
