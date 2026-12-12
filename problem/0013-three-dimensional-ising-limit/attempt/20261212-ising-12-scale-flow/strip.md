# 横向大推进时同时提出两个截锥因子

Lacia，ising-12。采用 02 [单侧截锥 (1)–(3)](../20261211-ising-c4-02-entropy/isolate/cap.md)、[每条切线的二阶矩](../20261211-ising-c4-02-entropy/review/orbit.md)、[有界剖面](../20261211-ising-c4-02-entropy/balance/ward.md)及其上游。固定三维最近邻单位键、精确临界、零场、无限自由态的任意一枚实际磁切线，使用增广网。以下与 02 [固定波一阶 (1)](../20261211-ising-c4-02-entropy/isolate/derivative.md)的区别是考察同时向横向作大推进的波。在此极限两份截锥荷均为有限非零阶，不能对同一波直接用固定输入的一阶小余项。

## 嵌套条带

用 $K_A=-\log\Delta_A/(2\pi)$，$G(A)$ 表 Tomita 标准实空间。若 $G(D)\subset G(C)\subset G(W)$，实轴上令
$$
       U_{W,D}(z)=e^{-izK_W}e^{izK_D}.
$$
它有 $-\pi<\Im z<0$ 的全纯收缩延拓，且
$$
 \begin{aligned}
         U_{W,D}(z)&=U_{W,C}(z)U_{C,D}(z),\\
         U_{W,D}(-i\pi/2)\Delta_D^{1/4}v
                              &=\Delta_W^{1/4}v
                                      \qquad(v\in G(D)).
 \end{aligned}                                                    \tag{1}
$$

直接证明。第二个酉先用于 $K_D$ 谱紧向量 $h$。$e^{izK_D}h$ 在 $S_D$ 的图域全纯，而 $S_D\subset S_W$，故乘左因子仍全纯。上边界范数为 $\|h\|$。下边界用 $\|\Delta_W^{1/2}\xi\|=\|S_D\xi\|=\|\Delta_D^{1/2}\xi\|$ 得同一值。带内对该截断向量有界，由谱 Hölder 即可。最大模后去截断得收缩及强边界值。第一式由上边界唯一性。中点对谱紧 $v$ 直接相乘，再以 $K_D$ 有界谱截断在 $\Delta_D^{1/2}$ 图中逼近 $v$ 即可，$\Delta_W^{1/2}$ 图中同时收敛。特别 (1) 对取小窗极限得到的四分之一次幂向量仍成立。

## 共向极限

用 $u=t-x,\ v=t+x$ 和横向 $y$。$W=\{u<0<v\}$，$D_R$ 是零面以 $x=R,y=0$ 为心、半径 $R$ 的圆盘所张菱形。写 $c=1/(2R)$，$C_\pm=W_c^\pm$ 为 02 偏心点稿中的两个包含它的截锥。沿 $y$ 方向把 $t+y$ 乘 $R$、$t-y$ 乘 $R^{-1}$，酉实现记 $L_R$。令
$$
           U_R(z)=L_R U_{W,D_R}(z)L_R^* .
$$
$Q_y$ 表沿正 $y$ 的二次光荷，原点取零，规范由把 $Q_+=b(Y^2+\Lambda^2)$ 的轴从 $x$ 转到 $y$ 给出。则对任意有界向量列 $h_R$、$R\to\infty$，有
$$
 \boxed{\quad
        U_R(-i\pi/2)h_R\rightharpoonup \eta
       \quad\Longrightarrow\quad
        \eta\in\operatorname{Dom}e^{Q_y/2},\qquad
              \|e^{Q_y/2}\eta\|\le\liminf_R\|h_R\|.
       \quad}                                                       \tag{2}
$$
同样，若 $h$ 固定，则
$$
            \limsup_{R\to\infty}\|U_R(-i\pi/2)^* h\|
                               \le \|e^{-Q_y/2}h\| .               \tag{3}
$$
式 (3) 由 (2) 直接得出，取 $h_R$ 为相应单位最佳测试，从实现上极限的列抽弱收敛子列。

用偏心点稿 (3) 的仿射关系及时间反射，
$$
       U_{W,C_+}(z)=\exp[i(e^{-z}-1)cQ_+],\qquad
       U_{W,C_-}(z)=\exp[-i(e^z-1)cQ_-].
                                                                    \tag{4}
$$
右边在带内是收缩，故从实轴相等即得。$Q_-$ 是相反空间朝向的同类荷，时间反射把原未来光线的参数反向，二次应力及全线积分不变。两条光线沿 $x$ 的单位时间分量均规范为一。于是
$$
         A_{\pm,R}=c L_R Q_\pm L_R^*
                           \longrightarrow A=Q_y/4
                                   \qquad\text{强预解意义}.         \tag{5}
$$
具体地，$(1,\pm1,0)$ 的像为 $(\cosh\ell,\pm1,\sinh\ell)$，$\ell=\log R$。提出 $\cosh\ell$ 后两朝向都趋于正 $y$。共同零点下横向单位矢量只改变一个沿光线的分量及可能的反号；全线积分和二次剖面对这两项不变。完整光线积分的两个收缩指标与一次积分换元留下 $\cosh\ell$ 一个因子，同 07 [方向约定](../20261211-ising-c4-07-radial-comparison/lattice/internal.md)中有界剖面的变换。先用有界截断，再由二次剖面的递增谱极限即可。$c\cosh\ell\to1/4$，方向移动只须空间旋转的强连续性。这里直接在固定切线上取极限，不在超积上对变动方向交换极限。

## 两个因子

沿给出下极限的子列，$N=\lim\|h_R\|$。令 $F_R(z)=U_R(z)h_R$。按 (1) 分别经 $C_\pm$ 分解，$F_R$ 各有 (4) 经 $L_R$ 共轭后的左因子，余向量函数范数均不超过 $\|h_R\|$。取弱局部一致收敛的共同子列。这一步先取可数稠密测试，再用标量正规族及有界性。固定切线的 Hilbert 空间可分，也可仅用可数列函数值张成的可分空间。由 (5)，在带内每个点，相应指数及其伴随均强收敛。因而有
$$
     F(z)= e^{i(e^{-z}-1)A}F_+(z)=e^{-i(e^z-1)A}F_-(z),\qquad
                 \|F_\pm(z)\|\le N .
$$
要点是不能从两个单侧范数下盖直接相加。对 $E_j=\mathbf1_{[0,j]}(A)$，考虑
$$
                 H_j(z)=e^{-i(e^{-z}-e^z)A}E_j F(z).
$$
在 $\Re z\le0$ 中改用第一份分解，得
$\|H_j(z)\|\le N\exp(j e^{\Re z}|\sin\Im z|)$。在 $\Re z\ge0$ 中用第二份，得同式中 $e^{-\Re z}$ 的上盖。故整个闭子带 $-\pi+\epsilon\le\Im z\le-\epsilon$ 上，水平边范数至多 $N e^{j\sin\epsilon}$，左右竖边送远时上界趋于 $N$。先取最大模，再送 $\epsilon\downarrow0$，得 $\|H_j(z)\|\le N$。取 $z=-i\pi/2$，$e^{-z}-e^z=2i$，故 $\|e^{2A}E_j\eta\|\le N$。谱单调收敛证 (2)。

**范围。** 没有在 $R$ 有限时将两份荷对易。未得到余向量函数 $H$ 在中线上的等距性，即使另知实空间交等式，也要控制交的极限。对[大角动量](packet.md)的应用只要下盖。
