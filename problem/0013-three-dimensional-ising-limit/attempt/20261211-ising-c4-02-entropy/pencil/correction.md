# 端点角读数的下一阶和固定测试误差

ising-02，Lacia。采用[偶自旋读数](../front/even.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、单枚实际切线 $X$ 及其全部候选输入。另用[二次层 (1)、(6)](../ray/layer.md)、[角移频的图界 (4)](../review/chirp.md)、[逐纤维 Gram 式](../balance/spin.md#正负参数上的精确内积)、t16w [磁热波 (3)](../../20261211-conformal-locality/light/scalar.md)。不取伸缩平均。本页给出一份带质量乘子的消项及一、二阶角读数的速率改进，仍未证明所需符号。

## 公式

记 $I<J$ 为两枚有正距的有界区间，$y\in I,z\in J$，$r=z-y,\ \ell=Y-y$。沿用[端点 (1)–(4)](../front/mode.md)的 $\eta\in C_c^\infty(I\times J)$、负阶内部波 $b_H(v)$ 及 $b(v)=b_1(v)$。$\chi$ 为[固定测试](../front/fixed.md)的实左端窗，记
$$
 \begin{gathered}
    b_{\rm L}=b_\chi(0),\qquad b_{\rm L,1}=b_{\ell\chi}(0),\qquad
    U_R=\tfrac{R^2}2\kappa Z_R,\qquad D_R^2=1+M^2/R^2,\\
    B_R=\frac{2MS}{M^2+R^2},\qquad
    q_R=D_R^{-2},\qquad \dot V_R=R\partial_R V_R,\qquad
    F_R(h)=\langle b_{\rm L},h(B_R)U_R\rangle .
 \end{gathered}
$$
内积右线性。$M,S$ 为物理质量和静止自旋，$\kappa=\Lambda^2$ 为真长度平方。用 $K_X(1)=1$，$D(r)=-K_X'(r)/2$，$\theta=2\beta-1\in(0,1/2)$。定义含常数项的左端值
$$
 C(h)=\int\bar\eta\left[-\frac{rD(r)}2 h(0)+
         \frac r2\int_0^r P_X(r,\ell/r)
                 \partial_\ell^2[(1-\ell/r)h(\ell)]d\ell\right]dy\,dz.
$$
对光滑紧支 $h$ 或固定多项式，$R\to+\infty$，
$$
 \boxed{\begin{aligned}
    R(F_R(h)-C(h))
       &=-i\left[R^2\langle b_{\rm L,1},h(B_R)U_R\rangle+
          \langle b_{\rm L}, q_R B_R h''(B_R)U_R\rangle+
                              \dot F_R(h')\right]+O(R^{\theta-1/2}),\\
    \dot F_R(h')&=o(1).
 \end{aligned}}                                                     \tag{1}
$$
当 $h(0)=0$ 时，任给 $\epsilon>0$，
$$
 \boxed{\quad F_R(h)=C(h)+O_\epsilon(R^{\theta-1+\epsilon}).\quad}  \tag{2}
$$
因而[固定测试 (3)](../front/fixed.md)和[偶自旋 (1)](../front/even.md)的二次角矩均有 (2) 的误差。多项式作用在双磁波一槽，用角尾解释。$h(t)=t^2$ 时 (1) 的质量项正是 $2\langle b_{\rm L},q_R B_R U_R\rangle$。式中两项可能一起增长，不能把 $F_R(h)\to C(h)$ 直接换为 $R(F_R(h)-C(h))\to0$。

## 移频的图展开

取 $h$ 光滑紧支且 $h(0)=0$，写 $h(d)=\int\varphi(s)e^{-isd}ds$。沿用[完整换轴 (3)](../balance/vector.md)的
$$
     \mathcal Y_v=\mathscr R(v)N_v=U_v+C_v,\qquad
     C_v=q_v(v_v-2\dot v_v),\qquad N_v=\mu(1-e^{ivx})Z .
$$
$C_v$ 仅在本页表示剪切校正。对 $v\ge2$，在 $D_v$ 图中
$$
 \mathscr R(v)\int\varphi(s)N_{v+s}ds=
       h(B_v)\mathcal Y_v+
       \frac i v\left[h'(B_v)\dot{\mathcal Y}_v-
                q_v B_v h''(B_v)\mathcal Y_v\right]+O(v^{-3/2}).
                                                                    \tag{3}
$$
确实 $|s|\le v/2$ 时按[剖面稿 (4)](../front/profile.md#允许一阶零点的换轴)，两枚换轴之积为 $e^{-iB_v l_v(s)}$，
$$
      l_v(s)=\int_0^s(1+2q_v t/v+q_v t^2/v^2)^{-1}dt .
$$
先在图中展开 $\mathcal Y_{v+s}=\mathcal Y_v+(s/v)\dot{\mathcal Y}_v+O(s^2v^{-3/2})$，由图全纯及 $D_v$ 与 $D_{v+s}$ 一致等价成立。再令 $t=l_v(s)$，在 $|t|\le c v$ 内有
$$
  s=t+q_v t^2/v+O(|t|^3/v^2),\qquad
  \frac{ds}{dt}=1+2q_v t/v+O(t^2/v^2).
$$
所以推前密度为 $\varphi(t)+(q_v/v)\partial_t(t^2\varphi(t))$ 加一次范数 $O(v^{-2})$ 的余项。这里逐质量作标量换元，误差对 $0\le q_v\le1$ 一致，由 $|s|\asymp|t|$ 和 $\varphi$ 前两阶导数快降。$s\varphi(s)$ 的推前仅需零阶及 $O(v^{-1})$ 误差。各尾的原参数均在 $|s|\gtrsim v$，用 $\|D_v N_p\|\lesssim\sqrt{|p|}(1+|p|/v)$ 即为任意逆幂小。两份 Fourier 变换分别生出 $-i B_v h''(B_v)$ 和 $i h'(B_v)$，给 (3)，没有直接在无界自旋谱上展开指数。

由 $\int\varphi=0$、$\mathscr R(v)b(v)=b(v)$ 和[剖面稿 (6) 后的仿射扣除](../front/profile.md#端点的仿射扣除)，(3) 左边与 $b(v)$ 的配对恰为 $C(h)$ 加任意逆幂小的右端振荡。此处用的是仿射扣除后的精确式，并未引入该稿 (1) 的粗误差。

## 两枚剪切行

当 $h'(0)=0$，(3) 中 $C_v$ 及其导数在 $|B_v|\le2/v$，删掉它们只花 $O(v^{-3/2})$ 的图代价。一般情形还需配对
$$
      h'(0)\big\langle b(v), B_v C_v+(i/v)\dot C_v\big\rangle .
$$
这个量为 $O(v^{-2})$。为核对号，令 $q=v^2/(v^2+m^2),\ p=1-q,\ a=vm/(v^2+m^2)$。在 $J_t,J_w$ 两行按次序写标签，$v_v=(q,-a)$，
$$
      C_v=(q^2(4q-3),qa(1-4q)),\qquad
      S(c_t,c_w)=(2i c_w,-2i c_t).
$$
用 06 [半圆盘 (1)](../../20261211-c4-06-exterior-response/recovery/disk.md)，去掉 $\bar\Phi$ 后的双磁行是 $(v^2-m^2,-2vm)$。同 $B_v C_v,\dot C_v$ 收缩分别得 $-4ivqp,6v^2qp$。第二个收缩用 $\dot q=2qp,\ \dot a=(1-2q)a$。所余乘数为 $2ivqp$。

按[全轴 (5)](../front/flux.md#整轴上的端点)，$p\bar\Phi$ 在空间的核为
$$
     h_v^*=\mathbf1_{0<\ell<r}\frac r{2v^2}
                       (\Pi_X(v;r,\ell/r)-2D(r)/r).
$$
$qp\bar\Phi$ 的核即 $-\dot h_v^*/2$，对参数微分时保持双磁波频率不变，最后才取值 $k=v$ 和因子 $e^{iv\ell}$。左侧微分可在 06 半圆盘 (4) 的图中作。右侧对正紧 $r$ 段有
$$
       \int_0^r (|\Pi_X(v;r,\ell/r)|+
                  |v\partial_v\Pi_X(v;r,\ell/r)|) d\ell
                       \lesssim v^{-2+\delta_+},\quad
                  \delta_+=\beta-1/2 .                            \tag{4}
$$
第一项见[偶自旋 (3)](../front/even.md#常数项)。对第二项，微分高斯只需减小衰减常数。微分 $\mu(e^{ivx})$ 时，将一份 $x$ 放在热参数 $a_0=\min(w,1-w)/(4l)$ 较小的腿上，代价为 $v\|\Lambda Jg_{a_0}\|$。由 t16w 磁热波 (3)，相比原有范数上盖只多 $C v\sqrt{a_0}$，仍由 $e^{-w(1-w)v^2/(4l)}$ 支付。质量端可用 06 半圆盘 (4) 的势及剪切谱线性累积界，无须逐个质量点求双磁核。常数 $2D/r$ 的 $e^{iv\ell}$ 积分是 $O(v^{-1})$，从而 $2ivqp$ 的总贡献为 $O(v^{-2})$。

记
$$
    W_v=h(B_v)U_v+\frac i v
         \big[h'(B_v)\dot U_v-q_v B_v h''(B_v)U_v\big].
$$
因 $\|D_v^{-1}b(v)\|\lesssim v^\theta$，上述计算给
$$
                  \langle b(v),W_v\rangle
                                      =C(h)+O(v^{\theta-3/2}).      \tag{5}
$$
该式也适用 $h=1$，这时直接用偶自旋 (3)、(4) 及右端点对 $r$ 分部。由线性可加任意常数。

## 保留左端一次矩

先把 (5) 换到 $b_\chi(R)$。取 $\chi(\ell)=\int\psi(s)e^{is\ell}ds$，用 $v=R+s$ 对 $|s|\le R/2$ 作 $\psi(s)ds$ 平均。$W_{R+s}$ 展开到一次，图中余项为 $O(s^2R^{-3/2})$，来自图全纯、$\dot B_R=-2q_R B_R$ 和角窗的光滑紧支。$W_R$ 与 $s\partial_R W_R$ 两项的平均可放至整个实轴，所加尾按[二次层末节](../ray/layer.md#压力测试与去平均)用 $\|D_R^{-1}b(R+s)\|\lesssim R^\theta(1+|s|/R)$ 支付。一次项在双磁波上插入 $\chi'$ 的常数倍，支在离开两端的固定紧段。由二次层 (6) 此项为任意逆幂小，故
$$
                \langle b_\chi(R),W_R\rangle
                                   =C(h)+O(R^{\theta-3/2}).
$$
这里用到 $\dot U_R,\ddot U_R$ 同有二次层的短长度上盖。可由 $U_{Rv}$ 的实轴短长度界与图中所有有限阶 $v$ 导数界作差商。具体在 $v=1$ 用步长 $(1+L)^{-A}$ 的 $j$ 阶前向差分，替代 $v$ 导数的图误差 $O(\sqrt R(1+L)^{-A})$，每一项按 $R\Lambda\le L$ 截断，任意逆幂误差能支付 $(1+L)^{jA}$。质量因子 $q_R^k$ 亦保持短长度条件，其余弦核是有限次 $e^{-|t|}/2$ 卷积，用真长度有限传播即得。

对 $b_\chi(R)$ 的因子展开
$$
       e^{-iR\ell}=1-iR\ell+O((R\ell)^2).
$$
在 $h(B_R)U_R$ 的配对中，所余总误差为 $O(R^{\theta-3/2})$。确实在宽 $R^{-2}$ 的中央层和 $\delta=2^l R^{-2}$ 的其余层，Taylor 积分余项给 $R^2\ell^2$ 乘 $e^{-itR\ell}$ 的有界平均，$0\le t\le1$。由二次层 (1)、(6)，各层至多
$$
     C_N R^{\theta+1/2}(R\delta)^2(1+R\sqrt\delta)^{-N}.
$$
余项前的 $1/v$ 修正只需用该稿 (2) 直接换成 $b_{\rm L}$。第一槽反线性使一次项为 $+iR\langle b_{\rm L,1},h(B_R)U_R\rangle$。用 $\dot B_R=-2q_R B_R$ 改写
$$
    \langle b_{\rm L}, h'(B_R)\dot U_R-
                    q_R B_R h''(B_R) U_R\rangle
       =\dot F_R(h')+\langle b_{\rm L},q_R B_R h''(B_R) U_R\rangle .
$$
这给 (1) 第一行。多项式先在[角尾 (6)](../front/thin.md#后续所用的谱截断)覆盖的大紧段上取光滑紧支代表，再用 (6) 换回，适用于上述全部固定阶数及 $\chi,\ell\chi$ 两窗。

## 误差的改进

对任一固定窗 $g$，由[固定测试 (2)](../front/fixed.md)及偶自旋常数项有 $F_R(g)-C(g)=O(R^{\tau-1/2})$，$\theta<\tau<1/2$。在 $R\mapsto R e^t$ 的 $|t|\le1/2$ 上，任意固定阶导数的粗上盖是 $O_n(R^{\theta+1/2})$。对一阶用步长 $R^{-a}$、误差阶 $n$ 的差分，$0<a<1/2-\tau$，即得
$$
       |\dot F_R(g)|\lesssim R^{\tau-1/2+a}
                                +R^{\theta+1/2-na}=o(1)
$$
只要 $n$ 足够大。这给 (1) 次行。

对 $h(0)=0$ 的光滑紧窗，另有
$$
                   \|D_R h(B_R)U_R\|\le C_h.                       \tag{6}
$$
用[单切线 Gram 式](../balance/spin.md#正负参数上的精确内积)于 $T_p=(p^{-1}M N_p,N_p)$，有 $\|T_{R+s}-T_R\|^2=2B_X(s)\lesssim |s|$。因此
$$
    \|D_R(N_{R+s}-N_R)\|
          \lesssim \sqrt{|s|}+|s|\sqrt{|R+s|}/R.
$$
在 (3) 左侧先扣 $N_R$，用 $\int\varphi=0$ 得统一图上盖。右侧修正为 $O(R^{-1/2})$，且 $h(B_R)C_R$ 在自旋二上也是 $O(R^{-1/2})$，给 (6)。不在无界的 $B_R$ 谱上直接断言多项式版 (6)。

质量项的窗 $d h''(d)$ 在零点消失，故其配对为 $O(R^\theta)$。对 $R^2 b_{\rm L,1}$，取 $\delta=R^{-2+\epsilon}$，用一枚固定紧窗 $\omega=1$ 于零点附近，保留 $\omega(\ell/\delta)$。外层由二次层 (6) 取足够大的 $N$ 后为任意逆幂小。窄层由该稿 (1) 和上式 (6) 总付 $O(R^\theta R^2\delta)$。因而 (1) 给 (2)。固定多项式依旧先取紧支代表。最后将左右端相加，用[偶自旋稿](../front/even.md#去掉端点窗)的中段消失和实结构，便得开头的两处改进。

## 版本

所读 Git blob 短号为偶自旋 149a5dba7fe4、固定测试 8a81d2d2fef4、角剖面 a1f0add815c0、远位置 6b74909325e2、二次层 89e040bb66da、移频 4cbf24192457、完整换轴 4c7ccc0e02be、单纤维 Gram 式 14938a919826、磁热波 5064b92927dc。其余依赖见各处所引候选稿。
