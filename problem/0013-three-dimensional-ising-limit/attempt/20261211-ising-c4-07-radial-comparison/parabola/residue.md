# 相切盘模生成元的混合二阶项与指标下界

ising-max-07，Lacia，2026-12-12 UTC。固定[盘楔边界 (1)–(3)](boundary.md)的实际切线、增广外正则盘、两曲率 $a,b$ 与上游候选输入。采用[两个平移 (1)–(5)](plane.md)时 $a,b$ 仍表曲率，平移动量只在所引页内用。这里读相对模酉在普通实模时间零的导数。与 02 [模平方根的交叉项 (3)](../../20261211-ising-c4-02-entropy/isolate/cubic.md)的区别是边界导数给出虚部，容许一般复输入。

## 一侧公式

写 $A=Q_+, B=Q_-$，$v$ 同时支在 $A\le L,B\le M$，$h=aL+bM$。$R$ 为盘楔边界稿的导数。记
$$
    r(v)=\langle v,Rv\rangle,\qquad C[v]=\Im\langle Av,Bv\rangle .
$$
在 $v\in\operatorname{Dom}K$ 时 $Rv=(K-K_D)v$。设 $\Theta_D(q)=W(q)^*$ 为实边酉。两单侧边值分别为 $\Theta_A=e^{-ia(1-1/q)A}$，$\Theta_B=e^{-ib(q-1)B}$。有
$$
 \boxed{\begin{aligned}
   r(v)={}&a\langle v,Av\rangle+b\langle v,Bv\rangle
                -2ab\, C[v]+\mathcal R(v)+\mathcal E(v),\\
    \mathcal R(v)={}&
        \int_{\mathbb R}\|(\Theta_D-\Theta_A-\Theta_B+1)v\|^2
                               \frac{dq}{2\pi(q-1)^2},\\
       |\mathcal E(v)|\le{}& C_0\,ab L M\, h\,e^{2h}\|v\|^2 .
 \end{aligned}}                                                      \tag{1}
$$
$\mathcal R$ 非负，但未得它为二阶小量。故 (1) 最直接给出带符号的下盖，不能据此断言二阶导数存在。

令 $F_J(q)=(\Theta_J(q)-1)v$，$J=A,B,D$，用 (1) 中的积分权。则
$$
   \|F_D\|^2=r(v),\quad
   \|F_A\|^2=a\langle v,Av\rangle,\quad
   \|F_D-F_A\|^2=r(v)-a\langle v,Av\rangle ,
$$
交换 $A,B$ 有同式。第一、二式由边界稿 (3) 的 Poisson 证明用于各自收缩，第三式因实边上
$\|(\Theta_D-\Theta_A)v\|=\|W\Theta_A v-v\|$。由平方展开，
$$
         r(v)=\|F_A\|^2+\|F_B\|^2-2\Re\langle F_A,F_B\rangle
                                      +\mathcal R(v).               \tag{2}
$$

## 一枚留数

在穿孔复平面取
$$
       g(z)=\frac{\langle F_A(\bar z),F_B(z)\rangle}{(z-1)^2}.
$$
两份谱各自有界，故 $g$ 全纯，$1$ 可去。$0$ 附近沿上半圆 $\|F_A(\bar z)\|\le2\|v\|$，$F_B$ 有界。无穷远沿下半圆 $F_B$ 有界，且 $F_A(\bar z)=O(1)$。实轴从左到右，绕零取上半小圆，再用下半大圆闭合。两弧贡献均趋零，方向顺时针且包住零。于是
$$
           \langle F_A,F_B\rangle=-i\,\operatorname{Res}_{z=0}g(z).
                                                                    \tag{3}
$$
先在单位圆上将两槽各除一份 $z-1$（第一槽先除 $\bar z-1$），再展开指数。两首项的配对为 $ab\,\langle Av,Bv\rangle/z$。剩余部分由 $|1-1/z|,|z-1|\le2$ 得模至多 $C abLM h e^{2h}\|v\|^2$，在 $1$ 处连续取值。故 (3) 的实部首项为 $ab C[v]$。代入 (2) 得 (1)。全程没有在任一槽直接取 $ABv$ 或 $BAv$。

## 若 C 失败

在[两个平移 (1)](plane.md)的同一条实际切线上，可取常数 $c_1,c_2,c_3>0$，使对每个充分大的 $\lambda$，有一份 $\dim V_\lambda\ge c_1\lambda$ 的子空间 $V_\lambda\subset\mathcal D_\lambda$，其上对所有 $a,b>0$ 及 $(a+b)\lambda^2\le c_2$ 同时有
$$
   \boxed{\quad
    \langle v,(K-K_D)v\rangle
      -a\langle v,Av\rangle-b\langle v,Bv\rangle
                   \ge c_3 ab\lambda\|v\|^2 .
          \quad}                                                     \tag{4}
$$
取该页负支 $C[v]\le-\epsilon\lambda\|v\|^2$，$L=M=\lambda$。将 $c_2$ 取小使 $C_0(a+b)\lambda^3 e^{2(a+b)\lambda}\le\epsilon\lambda$。所用向量是三个严格类时平移动量平方根的逐变量偶 Schwartz 函数乘点波，因而属于推进域。在标量质量壳上直接对动量作推进，导数是动量坐标一次式乘原光滑乘子的偏导，平方根近零由偶性处理，故所有群微分在普通范数中存在。点波本身仅作分布，乘完以后才取导数。

固定切线上若两荷在单磁子空间强对易且约化该空间，则 $r(v)=a\langle v,Av\rangle+b\langle v,Bv\rangle$ 对该处全部双谱带波成立。事实上条带 Hardy 交在这一约化块上恰为 $\Theta_A\Theta_B$ 的像。对两单侧共同像内的函数先截联合紧谱，除两因子时，按 $|q|\le1$ 或 $|q|\ge1$ 分别最后除去一个有界逆的因子，故商在 Hardy 空间，边值等范。送谱截断趋一即得断言。两乘子给同一个闭像时相差常值右酉，因两个等距乘法之间的换元及其逆都是解析收缩乘子，在内点处互逆故处处酉，只能常值。若还含其它块，可用交投影的评价核公式限制 $\Theta_D(z)\Theta_D(w)^*$ 到该块，再令 $w$ 从内部趋到 $q=1$，三份实边此处均为一。故 $\Theta_D=\Theta_A\Theta_B$ 在该块成立。单磁上的强对易及约化在尺度固定点见[前稿末节](index.md#固定点)。

因此若能在每条斜率达标的切线上对 $a=b=\lambda^{-3}$ 将 (4) 左端除 $ab$ 后的正指标在任一门槛 $\epsilon\lambda$ 控制到沿一列为 $o(\lambda)$，则可得完整 C。条件只需用于单磁输入的共同低谱空间与推进域之交。已知的固定向量一阶展开并不控制这个数量。
