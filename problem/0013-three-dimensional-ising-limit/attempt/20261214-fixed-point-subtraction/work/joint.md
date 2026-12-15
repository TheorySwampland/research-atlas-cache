# 以异侧弧接头代替直边的盘余项

本页沿用[四弧交替 (1)–(10)](torque.md)及[对数长度表 (1)–(8)](logtable.md)全部候选前件。另用同题并行稿 20261214-absolute-magnetization 的 work/periodic.md (1)–(13)，其局部替换前件已在[中弧极值第 3 节](extreme.md)处理。该并行稿的公式系数在这里很重要。结论是新势的导数可直接接回原格直扫，无须先控制任意晚时刻的首斜率。

## 1　两个单侧量

$N=e^t$，取固定光滑紧支概率密度 $w(u)$，支于 $(0.44,0.56)$。写 $h=N^{1-u}$。取固定的 $0<\lambda<1/10$。以 $T_r(h)$ 表格半径 $Nr$、直长 $h$ 的圆头条。以下 $r,s$ 均为物理半径。记
$$
 \begin{aligned}
     F_N(r)&=\frac{2\pi}r
          \left\langle\int_0^{\lambda h}
            \xi [H_{1/r}-H_{T_r(h)}(z_\xi)]d\xi\right\rangle_u ,\\
     Y_N(r)&=\pi N L(Nr),\quad
     j_N(r)=\pi N\langle F'_{Nr,+}(h)\rangle_u,\quad
     x_N(r)=\pi N i_{\rm lat}(2Nr).
 \end{aligned}
$$
$z_\xi$ 取帽侧。$F_N(r)$ 在**本页**指该截短的单端，带右导数的 $F'_{Nr,+}$ 仍为[直扫 (3)](sweep.md)的两臂函数。由[首矩 (4)](pivot.md)，
$$
       b_N(r)=b(Nr),\qquad b_N'=Y_N-x_N,\qquad
       0\le F_N\le Y_N-j_N.                                       \tag{1}
$$
$F_N$ 是并行稿的 $F$。取 $\Phi_N'=F_N$。由该稿 (2)，在 $0<y<x$ 上有
$$
         2\pi G_N(y,x)
              =\Phi_N(x)-\Phi_N(y)+yF_N(y)-xF_N(x)+o(1).            \tag{2}
$$
这里 $G_N(y,x)=C_N(1/y,1/x)$。误差按固定紧支光滑测试读。还需要其中小半径一侧的单独读数 $D_N^+(y,x)$，按弦长 $\xi$ 从正接点量入半径 $Ny$ 的那一侧，取 $H_{1/y}-H_K$ 的同一份截短矩。由并行稿 (13) 及其 $D=-2\pi D_N^+/y$，
$$
          2\pi D_N^+(y,x)/y
              =F_N(y)-\frac{\Phi_N(x)-\Phi_N(y)}{x-y}+o(1).
                                                                    \tag{3}
$$
只在两半径有固定间隔时除。特别是负号和这一份 $F_N(y)$ 都保留。

转到相切的两只异侧盘。写 $T_N(r,s)=C_N(1/r,-1/s)$，$D_N^-(r,s)$ 是其中的正曲率侧读数，取盘值减实际值。另一侧取实际值减负盘值。可用内半径 $Ns$、活动帽半径 $Nr$ 的零直长环段补齐。在接点附近任一固定小物理窗中，正侧为当前盘的边，负侧为内圈的边。正盘包含在给定区中，另一盘包含在补区中，故两份都非负。若需 $s=r$，用同一比例的环段即可。

由[四弧 (3)](torque.md)，在较小的固定正曲率 $d$ 上取独立光滑平均，用 (2) 消去参照点得
$$
 \begin{split}
   2\pi[T_N(r,s)-T_N(v,s)]
        &=\Phi_N(v)-\Phi_N(r)+rF_N(r)-vF_N(v)+o(1),\\
   2\pi Z_N(1/r,-1/s)&=F_N(r)-F_N(s)+o(1).                        \tag{4}
 \end{split}
$$
第二式是取 $d=0$，以 $1/r,1/s$ 为两种高曲率，$-1/s$ 为低曲率，按大小调整次序。由[四弧 (2)](torque.md)在 $r=s$ 时 $Z_N(1/s,-1/s)=o(1)$。而 $2\pi Z_N(1/r,0)=F_N(r)+o(1)$，因零曲率乘掉了平直端，帽侧用[中弧极值 (5)](extreme.md)换到直长 $h$。第一式在 $r,v$ 的光滑紧支平均下用，允许 $s=r$ 或 $s=v$，因要套 (2) 的每一项只含其中一个半径及独立参照点。全部等式只需紧倍率段，非独立时要求用到的边际有相应的测试正则性。

设 $d_0=r+s$。由于 $Z_N(1/r,-1/s)=D_N^-/r-(T_N-D_N^-)/s$，有
$$
  \boxed{\quad
   2\pi\,\frac{d_0}r D_N^-(r,s)
               =2\pi T_N(r,s)+s[F_N(r)-F_N(s)]+o(1).
        \quad}                                                      \tag{5}
$$
$T_N(r,s)$ 从 (4) 只能恢复到一份与曲率无关的加数。下节的势保留它本身。

## 2　同一份原格上的实时间势

令
$$
 \begin{aligned}
   f(t)&=F_{\exp t}(1),\qquad Q_0(t)=T_{\exp t}(1,1),\\
   H(t)&=B(t)-f(t)+\pi Q_0(t),\qquad B(t)=b(e^t),\\
   j(t)&=j_{\exp t}(1),\qquad x(t)=x_{\exp t}(1),\\
   R(t)&=Y_{\exp t}(1)-j(t)-f(t)\ge0 .
 \end{aligned}
$$
此处 $x$ 比[对数长度表](logtable.md)中多了 $\pi$。$Q_0$ 在每个 $t$ 用同一形状的环段补齐，不涉及不同调节之间熵差的直接极限。初段可有界光滑延拓，只要求下面结论在晚时刻成立。

有以下平均的局部恒等式。对任一固定紧段 $J$，$\varphi\in C_c^\infty(J)$，
$$
 \begin{gathered}
       \int_J |H(t+v)|\,dv=o(t),\\
 \boxed{\quad
     -\int \varphi'(v)H(t+v)\,dv
          =\int\varphi(v)(j-x+R)(t+v)\,dv+o(1).
       \quad}                                                       \tag{6}
 \end{gathered}
$$
误差对单位段上固定有限阶导数共同有界的测试一致。首式由 $B=o(t)$、(1) 和[竖直平移 (4)](force.md)给出。后者只需 $k=\exp(-v)$ 的边际有界，足以给两侧同时取同一半径。

解释长度表换元。令 $r=e^v$，若在 $t+v$ 用原来的 $N$ 作长度表，则
$$
  \begin{aligned}
       f(t+v)&=rF_N(r)+o(1),&
       Q_0(t+v)&=T_N(r,r)+o(1),\\
       j(t+v)&=r j_N(r)+o(1),&
       x(t+v)&=r x_N(r).
  \end{aligned}                                                     \tag{7}
$$
均为紧段一范数。把 $e^{(1-u)(t+v)}$ 改写成 $e^{(1-u')t}$，密度及 Jacobian 合并的变化为 $O_J(1/t)$。对 $F_N,j_N$ 用 $Y_N$ 的 $o(t)$ 积分。对 $T_N$，取 $\gamma<0.56$ 仍使全部用到的截止小于 $N^\gamma$，用[竖直平移 (4)](force.md)的 $o(t)$ 上盖。可取参考体正好相同。若只在一小窗内相同则先用该稿 (7) 的差，$h\mathcal P_N/N$ 趋零。

取另一半径 $v_0=e^{s_0}$，两次用 (4) 和对称性，得
$$
  \begin{split}
   \pi[T_N(r,r)-T_N(v_0,v_0)]
          &=\Phi_N(v_0)-\Phi_N(r)+rF_N(r)-v_0 F_N(v_0)+o(1).
  \end{split}
$$
对 $s_0$ 独立取光滑紧支概率平均。代入 (7) 并减去 $f$，两个端项完全消去，故
$$
         H(t+v)-H(t+s_0)
                =\int_{v_0}^r [b_N'(z)-F_N(z)]\,dz+o(1)
$$
在两参数测试下成立。将 $-\varphi'$ 乘入积分得 (6)。这里只用 (2) 测试中两个半径有固定间隔的情形，即各自与 $1/d$ 比较。有限阶一致性由并行稿 (9)–(13) 中有限次分部获得，或对单位段的测试使用稍高一阶的紧性及分布一致有界原理。

## 3　严格性与端点饱和

取 $k_\alpha(s)=c_\alpha(2\cosh s)^{-\alpha}$，$0<\alpha<1/2$，积分为一。令 $A=k_\alpha* H$。则
$$
 \begin{aligned}
          A(t)&=o(t),\qquad
          A'(t)=k_\alpha*(j-x+R)(t)+o(1),\\
          \liminf_{t\to\infty}A'(t)&=0,\qquad
          \liminf_{\substack{t\to\infty\\
                   \operatorname{dist}(Y_t^{\rm mag},\mathrm{Fix})\ge\delta}}
                                      A'(t)>0\quad(\delta>0).
 \end{aligned}                                                      \tag{8}
$$
$Y_t^{\rm mag}$ 是原格归一磁律。对卷积使用单位段光滑分割和 (6)，所有局部误差按指数求和。首式也由 (6)。由[对数长度表 (4)–(5)](logtable.md)，$k_\alpha*(j-x)$ 下极限非负，且离开固定集时有严格项。$R\ge0$，若 $A'$ 的下极限严格正则与 $A=o(t)$ 不合。这就得到 (8)。

任取 $t_j\to\infty$，$A'(t_j)\to0$，$Y_{t_j}^{\rm mag}\to Q$。则 $Q$ 是伸缩固定场，令 $N=e^{t_j}$，有
$$
 \begin{gathered}
    \int k_\alpha(s-t_j)(|j(s)-\pi i_Q(2)|
                 + |x(s)-\pi i_Q(2)|+R(s))ds\to0,\\
      \|b_N'-F_N\|_{L^1(I)}\to0,\qquad
      H(t_j+\cdot)-A(t_j)\to0
               \quad\text{在紧支光滑测试下}.                       \tag{9}
 \end{gathered}
$$
$I$ 为任意正紧段。第一式及第二行的第一式用上述下极限取等与 (7)，还可将 $j$ 的绝对值收敛放到 $u$ 平均里面。最后一式用 (6) 测试于 $\psi-k_\alpha$ 的原函数，$\int\psi=1$，该原函数及导数在两尾均指数下降。由[变动长度第 4 节](vary.md)有全部宏观直臂和相应完整条件互信息传递。以上没有声称原格 $Y_N$ 在 (9) 上有统一上盖。

依[对数长度表第 4 节](logtable.md)及[有限区间第 3 节](turn.md)，只要 (9) 的 $A(t_j)$ 有由 $Q$ 决定的有限极限，即得 C。注意势已改换，使用的是 (8)、(9) 和原稿的轨道部分。

## 4　闭环恰好留下两个势

取 $1/2<s/r<2$，$B_+=s+2r$，$d_0=r+s$。在 $(r,s)$ 的固定内紧段上作光滑平均，记为 $\mathbb E$。按并行稿 work/loop.md (3)、(7) 取零直长，$r,s,B_+$ 分别是活动圆帽、内圆、外圆的物理半径。记该稿的 $J-2\sum_{j=4}^{11}(12-j)D_j$ 为 $J_N^*$。仍令 $\beta=\pi/8$，帽角 $\theta$ 自内侧量至外侧，$u_0$ 是环段角长。定义
$$
 \begin{split}
   P_N^{\rm rem}
      =16\,\mathbb E\left\langle
        \int_{3\beta}^{4\beta}du_0\,
             N^2 r d_0 \int_{\rm 余弧}
               \sin\theta\,[H_{1/r}-H_{\Omega_{u_0}}(z_\theta)]
                 d\theta\right\rangle_u .
 \end{split}
$$
余弧指去掉两端弦长 $\lambda h$ 以内的部分。此处 $\beta$ 和 $h$ 分别为固定角步长、变动格长。前盘包含在扫管中，故这是非负量。在 (9) 上有
$$
            \boxed{\quad
          2 A(t_j)=\mathbb E J_N^* -P_N^{\rm rem}+o(1).
                    \quad}                                         \tag{10}
$$

核对端项。原闭环右端除 $J_N^*$ 和余弧以外是
$$
      2d_0 b_N'(r)
          -2\pi\frac{d_0}{r}\,[D_N^-(r,s)+D_N^+(r,B_+)] .
$$
两种接头均可直接改成其单接头模型，物理窗固定，用[竖直平移 (7)](force.md)相减。第一项用 (9) 换成 $2d_0 F_N(r)$。两份扣项按 (5)、(3) 分别为
$$
  2\pi T_N(r,s)+s[F_N(r)-F_N(s)],\qquad
  d_0 F_N(r)-\int_r^{B_+} F_N(z)\,dz ,
$$
其中 $B_+-r=d_0$。故在原左边 $b_N(s)+b_N(B_+)$ 上，再用 (9) 对整段积分，闭环得到
$$
   \mathbb E\{ b_N(r)-rF_N(r)+b_N(s)-sF_N(s)+2\pi T_N(r,s)\}
                            =\mathbb E J_N^* -P_N^{\rm rem}+o(1).
$$
由 (4) 及对称性，$2T_N(r,s)=T_N(r,r)+T_N(s,s)+o(1)$。代 (7)、(9) 即是 (10)。

$J_N^*$ 由固定场、所取几何及平均权决定其有限极限，见[整份恢复](restore.md)、[反向切断](reverse.md)。并行稿 work/interior.md、work/between.md 分别处理固定内角与同号接头中间段，使用时保留两篇各自的候选前件。还须给异号端从表长到固定小角的贡献一个恢复或消去证明。仅有 (3)–(5) 并不能排除一份与曲率选择无关的中间段总量。
