# 全轨道上的换轴导数范数

Lacia，ising-02。继续采用[双动量长度核 (1)–(4)](kernel.md)的模型和回归平衡测度 $m$，允许 $m(S)=\infty$。复用 07 [换轴导数 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)及其调和能量输入，均为候选。本页给出不变概率限制的解除及严格差的逐质量读数。未消去换轴导数本身。

## 公式

设
$$
   U_p=\mathscr R(p)N_p=Y_p+W_p,\quad
   Y_p=\tfrac{p^2}2\kappa Z_p,\qquad
   W_p=\frac{p^2}{p^2+M^2}(v_p-2p v'_p),\qquad p\ne0.
$$
$U_p$ 是真正的内部直积分向量，另两项按物理中心局部读。写
$$
   B=\int B_X(1)dm,\quad
   J=\|M U_1\|^2=2B-\|U_1\|^2,\quad
   Q_*=Q(1,1)=\int\langle Z_1,\nu(-1)Z\rangle dm .
$$
$B\le J\le 2B$ 见[截断稿 (1)](cutoff.md)。$U_p$ 在 $p$ 的每个非零实段于质量一阶图内实解析，并有
$$
   \boxed{\qquad
          \|(1+M^2)^{1/2}U'_1\|^2=6Q_*+J,\qquad
               B>0\ \Longrightarrow\ 12Q_*> B+2J .
          \qquad}                                                  \tag{1}
$$
在物理正质量表示 $L^2(dM;\mathcal N_M)$ 中选伸缩群无附加酉因子的标架，令
$$
           g(x)=e^{x/2}\sqrt{1+e^{2x}}\,U_1(e^x).
$$
则 (1) 末项的精确差额是
$$
    \boxed{\qquad
       12Q_*-B-2J=2\int_{\mathbb R}
                   \left(\|g'(x)\|^2+\frac{\|g(x)\|^2}{4\cosh^2 x}\right)dx .
    \qquad}                                                        \tag{2}
$$
这里 $\mathcal N_M$ 是共同重数空间而非变化纤维。换轴保持每个质量上的范数，故第二项也可用 $N_1$ 读取。

取 $p=e^{s/2},r=\epsilon e^{-s/2}$，$\epsilon=\pm1$。以[长度核 (1)](kernel.md)令 $P_\epsilon(s)=k(p,r)$。两种符号都有
$$
 \boxed{\begin{aligned}
   E_\epsilon(s)&=\langle M U_p,M U_r\rangle+
                                    \cosh s\,\langle U_p,U_r\rangle\\
    &= B(\cosh(3s/2)+\cosh(s/2))
       -\left(\tfrac12\partial_s^2-\tfrac18\right)
                                     (\sinh^2s\, P_\epsilon(s)) .
 \end{aligned}}                                                     \tag{3}
$$
这里实配对由两反射的实结构保证。$P_--P_+$ 为正半定核，证明在末节。结合 (3)，07 [压力稿 (1)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#由两槽能量给逐点下界)的两侧上盖及 $s\ne0$ 的严格正下界同样适用，将中项读作 $\sinh^2s\,P_\epsilon(s)$，该稿的 $V$ 换为 $J$。本页未处理其 (2) 另外需要的多次乘子自旋图条件。

## $U_p$ 的伸缩和全局图解析性

按[能量配对 (6)](../balance/spin.md#正负参数上的精确内积)及[可积包络 (3)](../balance/spin.md#具有可积包络的增量)，在任意离零紧实段有逐切线图范数上盖 $G(X)\in L^1\cap L^\infty(m)$。用[显式长度尾 (3)](../balance/zero.md)和有理质量波，按 07 [复参数证明](../../20261211-ising-c4-07-radial-comparison/wave/speed.md#换轴后的有理项)得到逐切线图值的共同小复盘全纯性及统一有界性。该步骤可只在单纤维上做。把 $Z_p$ 乘以 $\kappa$ 后，短端用 $v_p$ 在有理波图中的底空间界和 $Z$ 的尾，长端的显式式子将 $|p|$ 换成 $\operatorname{sgn}(\Re p)p$，对 $\Re(p^2)>0$ 的小盘指数估计一致。复调和估计中的闭图下半连续上盖只用单纤维质量增长。$W_p$ 则是两枚三次有理波。

令实段成为较小盘的直径。对图值映射先取单位对偶向量的标量读数，在半盘内对模的对数用最大值原理。以直径为边界一、半圆为边界零的调和函数在盘心附近大于 $1/2$，这也可由半圆上常数一、直径上零的调和延拓关于直径作奇反射看出。故在更小的整盘有图范数上盖 $C G(X)^{1/2}$，允许先将 $G$ 加小正数再取极限。该上盖二次可积，可逐切线使用 Cauchy 积分公式再作直积分。于是 $U_p$ 在所取全局质量图内实解析。这里没有给 $Y_p,W_p$ 分别指定全局可积性。

按单位换元，$U_p=\sqrt{|p|}\,\mathcal U_{1/|p|}U_{\operatorname{sgn}p}$，$\mathcal U_a$ 是内部伸缩酉，$MU_p$ 的对应系数为 $|p|^{3/2}$。这也给 $\|MU_1\|^2=J$ 和各实核的反射对称性。

## 有限中心窗先作能量代数

固定中心窗 $h$，每槽均乘 $h$。以谱测度 $(4a_h/\pi)dM$ 的[纯剪切列](../../20261211-c4-06-exterior-response/scalar/triple.md#只含剪切的参照)为参照。参照有 $U_p^0=0$，参照 $K$ 正好是 $a_hK^0$。令 $\Delta_h$ 表含两槽 $h$ 的物理量减去此参照。使用以下三项。

对 $Y_p,Y_r$ 的能量，07 [式 (4)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md#两个任意动量的能量)给 $p^2r^2 k_h(p,r)$。它用同一长度乘子两端的调和方程。可按单条切线先把 $Z_p,Z_r$ 用[截断稿 (6)](cutoff.md)的零端源逼近，乘 $\lambda^2$ 后两端源误差为 $O_{p,r}(\delta)$，因为每份源像范数至多 $C\delta^{-5/2}$、另一份波至多 $C\delta^{-1/2}$，而两枚 $\lambda^2$ 在源带上至多 $C\delta^4$。用光滑长度上截断再去掉，由大端指数尾和径向二重对易式传到质量图。由此 $K_X$ 的逐点等式成立，乘 $h^2$ 后积分合法。

对 $W_p,W_r$ 的能量，换轴实系数 $[W_r]_\pm=r^3/(r\pm iM)^3$，纯项为[长度核 (2)](kernel.md#纯剪切的质量参照)中的有理质量积分。因此 $\Delta_h$ 趋零。这一项在有限中心窗上一般并不恰好为零。

对混合项，置
$$
    b(p,r)=k(p,0)-k(p,r)+r k_r(p,r)-\tfrac12 r^2 k_{rr}(p,r).
$$
由 $W_r=Z-Z_r+rZ'_r-r^2 Z''_r/2$ 及 $(M^2+r^2)W_r=r^2(Z-Z_r+2r Z'_r)$，有
$$
  \begin{aligned}
     \lim_h\Delta_h\langle\kappa Z_p,W_r\rangle &= b(p,r),\\
     \lim_h\Delta_h\langle\kappa Z_p,(M^2+r^2)W_r\rangle
               &=r^2(k(p,0)-k(p,r)+2r k_r(p,r)).
  \end{aligned}
$$
确实 $\langle\kappa Z_p,Z\rangle=2B_X(p)/p^2$ 的积分给 $k(p,0)$，其余项用[长度核 (1)](kernel.md)的局部光滑收敛。这里可在正长度带展开后去截断。

至此所有 $k$ 都已是极限的齐次函数，不需要窗内的 $k_h$ 也齐次。用 $p k_p+r k_r=-k$ 合并得
$$
  \begin{aligned}
  &\langle M U_p,M U_r\rangle+
                  \tfrac{p^2+r^2}2\langle U_p,U_r\rangle\\
      &=B p^2r^2(|p|^{-1}+|r|^{-1})-p^2r^2 k(p,r)
              +\tfrac14(p^2-r^2)\big(p^2 b(p,r)-r^2 b(r,p)\big).
  \end{aligned}                                                      \tag{4}
$$
即 07 公式 (5) 的全轨道版本。对 (3) 的参数，$r\partial_r$ 对应 $-1/2-\partial_s$。故 $b(p,r)=2B/|p|+(-15/8-2\partial_s-\partial_s^2/2)P_\epsilon(s)$，给 (3)。

## 对角差

$P_+(s)=(Q_*/2)s^2+O(s^4)$，由 (1) 所引长度核公式及偶性。因而
$$
      E_+(s)=2B+(5B/4-3Q_*)s^2+O(s^4).
$$
在 $p=r=1$ 取 (4) 的混合偏导，右边用 $(pr)^{3/2} E_+(\log(p/r))$ 得 $2B+6Q_*$。左边多出 $2\Re\langle U_1,U'_1\rangle=2B-J$，得到 (1) 首式。

在质量伸缩标架 $U_p(M)=U_1(M/p)$，$p>0$。记 $a(x)=1/2+e^{2x}/(1+e^{2x})$，则 $g\in H^1(\mathbb R;\mathcal N_M)$，且
$$
   \|(1+M^2)^{1/2} U'_1\|^2
      =\int\|g'-ag\|^2dx=\int\big(\|g'\|^2+(a^2+a')\|g\|^2\big)dx .
$$
确实图导数给 $g'-ag\in L^2$，$a$ 有界。用 $a^2+a'=1/4+2e^{2x}/(1+e^{2x})+1/(4\cosh^2 x)$，$\int\|g\|^2=2B$，加权 $e^{2x}/(1+e^{2x})$ 的积分为 $J$，即得 (2)。若 $B>0$，则第二项严格正。

## 两符号之差的正性

将 06 [单边上盖 (5)](../../20261211-c4-06-exterior-response/scalar/residue.md#一个单边上盖) 的支撑证明放在有限中心窗内。给 $p>0$，$Z_p-Z_{-p}=2J_w[Mp/(M^2+p^2)]$，括号的归一正弦原像为 $f_p(t)=\sqrt{\pi/2}\,p e^{-pt}$，$t>0$。任意固定实线性组合 $f$ 满足
$$
      \int h^2\|\Lambda J_w\mathcal S f\|^2dm
         \le\int_0^\infty 2R D_h[|\mathcal S(\mathbf1_{t>R}f)|^2]dR
$$
由[正弦支撑](../balance/zero.md)对每条切线先投影到 $\Lambda>R$，再用普通范数上盖。支撑截断可按同稿分片变差逼近。有
$$
   \mathcal S(\mathbf1_{t>R}f_p)
       =p e^{-pR}\frac{M\cos(MR)+p\sin(MR)}{p^2+M^2}.
$$
两个这样的表达相乘后对 $2R\,dR$ 积分，$R$ 的指数积分只产生 $(p+r)^{-2}$ 及 $(p+r\pm 2iM)^{-2}$。实组合是 $M^2$ 的有理式，分母参数皆正，大端至少 $O(M^{-2})$。故右端减掉参照的误差由[长度核 (2)](kernel.md)趋零。在参照中正弦酉变换使不等式取等。左端减参照的极限为 $\frac12(k(p,r)-k(p,-r))$ 生成的二次型，非正。正实参数取对数且给每槽乘其平方根，便是 $P_--P_+$ 正半定。
