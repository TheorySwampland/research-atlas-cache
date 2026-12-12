# 一枚有界正长度窗的严格下界

Lacia，ising-c2-08。采用[单参数逆矩 (1)–(7)](string.md)的实际切线和同一组候选前提。参考变换见 02 [Gaussian 公式](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)。与 03 [Bessel 尾 (1)](../../20261211-ising-c4-03-even-channel/support/bessel.md)的实预解尾积分上界配合，这里给**下界**。长度端只取一个有界正函数，二点端只取两枚预解值。t16y [一次自由变分取等](../../20261211-scale-rigidity/lacunary/reduce.md)在调和初值上使用整个径向变分。本页直接选定一枚正参数试探，不需要先输入调和初值。

## 检验

固定 $0<z<t$，例如 $z=1,t=4$。取任一 $0<\delta<1/4$，$\nu=1-\delta$。写
$$
 \begin{gathered}
    U_z=J[(m^2+z)^{-1}],\quad S_z=\int\frac{d\rho_X(m)}{m^2+z},\\
    u_z(r)=\frac{(\sqrt z r)^\nu K_\nu(\sqrt z r)}
                                {2^{\nu-1}\Gamma(\nu)},\qquad
    a(r)=u_t(r)/u_z(r),\qquad
    W_{\delta,z,t}(r)=a'(r)^2+(t-z)a(r)^2 .
 \end{gathered}
$$
$K_\nu$ 是修正 Bessel 函数，与磁二点记号无关。$u_z(0)=a(0)=1$。$W$ 在闭半轴有界、连续、严格正，且在大端按 $e^{-2(\sqrt t-\sqrt z)r}$ 衰减。则
$$
 \boxed{\begin{aligned}
    &\langle U_z,W_{\delta,z,t}(\Lambda)U_z\rangle
          -\left(\frac{S_z^2}{S_t}-S_z\right)\\
    &\qquad=
          \left\|(H+t)^{1/2}
                \left(a(\Lambda)U_z-\frac{S_z}{S_t}U_t\right)\right\|^2
             \ \ge\ 0 .
 \end{aligned}}                                                     \tag{1}
$$
在任意**一组**这样的 $(\delta,z,t)$ 取等，当且仅当这条实际切线的整场有磁维数 $1/2+\delta$ 的伸缩律。特别，在每枚实际切线上若能找到一枚 $\delta$，使 (1) 的左边非正，便有完整 C。允许各枚先用各自的 $\delta$，再按 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)收尾。等号或所需非正号仍待证。

还可取 $t=0$，令 $u_0=1,\ a=1/u_z,\ W_0=z a^2-a'^2$，这次是**上界**，
$$
  \boxed{\quad
       \langle U_z,W_0(\Lambda)U_z\rangle\le S_z ,
       \qquad W_0(r)>0,\quad
       W_0(r)\asymp e^{2\sqrt z r} r^{2\delta-2}\quad(r\ge1).
       \quad}                                                       \tag{2}
$$
单组 $(\delta,z)$ 取等有完全相同的结论。这里 $W_0$ 不再有界，但期望总是有限。后面还给出 (2) 余量的通常向量平方。

## 预解比

用热积分
$$
   u_z(r)=\frac{z^{1-\delta}}{\Gamma(1-\delta)}
                   \int_0^\infty s^{-\delta}e^{-zs-r^2/(4s)}ds .
$$
在正轴分部，得 $(w u_z')'=z w u_z,\ w(r)=r^{2\delta-1}$。由热积分，$u_z$ 严格正，$u_z'=O(r^{1-2\delta})$ 于零端。记
$$
            p_0(r)=\frac{w(r)u_z(r)^2}{\int_0^\infty w u_z^2}.
$$
这是参考质量测度 $m^{2\delta-1}dm$ 上，按参考长度读归一预解的密度。用两枚方程作差，
$$
        (p_0 a')'=(t-z) p_0 a,\qquad
        p_0(r)a'(r)=(z-t)\int_r^\infty p_0(s)a(s)ds .                \tag{3}
$$
尤其在正轴 $a'$ 无零点。大端公式可由
$K_\alpha(x)=\int_0^\infty e^{-x\cosh v}\cosh(\alpha v)dv$
取 $y=2\sqrt x\sinh(v/2)$ 后展开，给
$$
      K_\alpha(x)=\sqrt{\pi/(2x)}\, e^{-x}
                  (1+(4\alpha^2-1)/(8x)+O_\alpha(x^{-2})) .
$$
确实展开 $\cosh(2\alpha\operatorname{arsinh}(y/(2\sqrt x)))/\sqrt{1+y^2/(4x)}$ 到二次项，$y\ge x^{1/4}$ 的余部由 Gaussian 支配。由热积分求导，
$-u_z'/u_z=\sqrt z K_{\nu-1}(\sqrt z r)/K_\nu(\sqrt z r)$。
因 $|\nu-1|<\nu$，比值严格小于一，故在 $t=0$ 时 $0<a'/a<\sqrt z$。以上同时核对了 (3) 的无穷端、两种窗的符号及衰减。

## 平方恒等式

对任意实有界 Lipschitz 径向 $A$，用逆矩稿的零端原函数等距性和源正交性，有
$$
       \|(H+z)^{1/2}A U_z\|^2
           =A(0)^2 S_z+\|A' U_z\|^2,\qquad
       \langle\Phi,A U_z\rangle=A(0)S_z .                            \tag{4}
$$
这里 $A'$ 按真长度上的几乎处处导数取值，原函数可先由内紧支光滑导数在长度概率下逼近。取 $A=a$，展开 (1) 即得。

在 $t=0$ 取 $A=a_R=a(\min(r,R))$，$d\omega=\|\mathbf1_{\Lambda\in dr}U_z\|^2$。有
$$
     \|M a_R U_z\|^2
           =S_z-\int_0^R W_0\,d\omega-z a(R)^2\omega([R,\infty)).
                                                                    \tag{5}
$$
得 (2)。另在 (4) 取 $A=e^{\sqrt z\min(r,R)}$，由 $M^2\ge0$ 得
$\omega([R,\infty))\le S_z e^{-2\sqrt z R}/z$。
故 (5) 的末项为 $O(R^{2\delta-1})$。实际上 $M a_R U_z$ 有强极限。对 $T>R\ge1$，按 (4) 展开差，舍去 $-\int_R^T W_0d\omega$ 及其余非正项，得
$$
       \|M(a_T-a_R)U_z\|^2
              \le 2z a(R)\int_R^\infty a(r)d\omega(r)
              \le C R^{2\delta-1}.
$$
末步按单位带求和，使用刚得的指数尾及 $a(r)\asymp e^{\sqrt z r}r^{\delta-1/2}$。极限向量的平方范数即 (2) 的余量。$a_R U_z$ 本身无需通常向量收敛。

## 等号先定长度密度

以下两种情形一起证明。令 $f=U_z/\sqrt{P_z}$，写 $p\,dr$ 为其真长度概率，$b$ 为支撑上端。若 (1) 取等，$(H+t)a f$ 是零端源。若 (2) 取等，$M a_R f\to0$。因此对每个内紧支光滑 $\sigma$ 及其零端原函数 $k$，
$$
           \int_0^b \big(a'\sigma+(t-z)a k\big)p\,dr=0 .            \tag{6}
$$
正参数时用 $k f$ 作测试。零参数时先用 $a_R$，由 $M a_R f\to0$ 及 $a p$ 的可积性取极限。两种情形都只需 (4) 的极化。

换积分次序给 $p a'=(z-t)\int_r^b p a$。和 (3) 比较，立得 $p$ 在 $(0,b)$ 正比于 $p_0$。具体地，两份严格正的尾的对数导数均为 $(t-z)a/a'$，故相差常倍。若 $b<\infty$，第一份在 $b$ 趋零，参考尾在 $b$ 仍严格正，矛盾。因此 $b=\infty,\ p=p_0$。

## 全质量作用和源常数

取 $\sigma\in C_c^\infty(0,\infty)$，$k'=\sigma a',\ k(0)=0$。如[逆矩稿 (7)](string.md#从一个原函数到全部原函数)，由径向链式有
$$
             (H+z)k f=\big((z-t)\sigma a-\sigma'a'\big)f .           \tag{7}
$$
所以这里是质量算子在全重数上的作用。正参数时在 $\sigma$ 支撑上用 $(H+t)a f=0$，近两端将 $a$ 换成平顶函数计算交换子。严格说，可用有界光滑导数在 $L^2(p\,dr)$ 逼近 $a'$，先用 (4) 取质量图极限。零参数时改用 $a_R$ 并固定 $\sigma$ 支撑在 $R$ 以内。形如 $\sigma H a_R f$ 的误差在质量型反对偶趋零，由 (5) 的等号和 $\sigma$ 保图即得。右侧是普通向量。

(7) 右边的函数乘 $p$ 正好为 $-(\sigma p a')'$。因 $p a'$ 在内段光滑且无零点，这些函数张成 $L^2(p\,dr)$ 中常数正交补的稠密子空间。令 $V$ 为零端原函数，按 (3) 有
$$
          V^*\big((z-t)\sigma a-\sigma'a'\big)=\sigma a' .
$$
故 $L^{-1}$，$L=H+z$，在这份正交补上恰按 $VV^*$ 作用，且没有向径向空间以外的分量。还须处理常数方向。这里需留意，单靠上述稠密性没有直接给出 $L^{-1} f$ 的径向性。

用 $h'=F/p,\ h(0)=0$，$F$ 是 $p$ 的右尾。已知 $p=p_0$，所以
$$
            \sigma_0=\frac{h'}{a'}
                 =\frac{F}{(z-t)\int_r^\infty p a}
$$
在零端趋于有限常数，但可能在大端增长。在 (7) 先用内截断 $\sigma_0\chi$。得到的 $k'$ 为 $h'\chi$，而右侧函数为 $\chi-\chi'h'$。为保留零端源，以下改用型配对的闭性证明。

取任意 $v$ 在质量型域，令 $d\langle f,\mathbf1_{\Lambda\in dr}v\rangle=d(r)p(r)dr$，并以 $j\in L^2(p\,dr)$ 表原函数子空间上的图配对，
$$
        \langle L^{1/2}(V l) f,L^{1/2}v\rangle
                        =\int\bar l j p\,dr .
$$
对 (7) 中的测试有 $\int\overline{\sigma a'}j p=-\int(\bar\sigma p a')'d$，故 $d'=j$ 于开正轴。由 $1/p$ 到零端可积，$d(0)$ 存在。为确定零端值还须用 $a$ 在该处的通量。取光滑 $\sigma$ 在零附近为一、在大端为零，仍取 $k'=\sigma a',\ k(0)=0$。由同一链式，此时多保留一项，
$$
     L(k f)=\big((z-t)\sigma a-\sigma'a'\big)f
                 +(\gamma-1)\Phi/\sqrt{P_z},
        \qquad
        \gamma=\begin{cases}S_z/S_t,&t>z,\\ 0,&t=0.\end{cases}       \tag{8}
$$
确实 $[L,k]=\sigma[L,a]-\sigma'a'$，$k(0)=0$，$a(0)=1$，故零端贡献为 $\sigma(0)(\gamma-1)\Phi/\sqrt{P_z}$。零参数时仍用 $M a_R f\to0$ 先在型对偶取极限。取 (8) 与 $v$ 配对，在标量积分中分部并用 $d'=j$，有
$$
      (1-\gamma)\langle\Phi,v\rangle/\sqrt{P_z}
               =(p a')(0)\,d(0).
$$
取 $v=f$ 给 $(p a')(0)=(1-\gamma)S_z/P_z$，系数非零。于是任意 $v$ 的源值等于其径向投影 $d f$ 的源值。又 $d=d(0)+Vj$，故 $d f$ 在质量图。合并常数方向与原函数方向，质量型在该径向投影下正交分解，径向空间约化 $L^{-1}$，并给出[逆矩稿 (3)–(4)](string.md#矩阵和等号)的全部公式。

最后须确认 $S_z/P_z$ 为参考值。可直接在 (6) 放宽到 $k=1$，这次保留源，得
$$
       (1-\gamma)S_z/P_z=(z-t)\int p a .
$$
这式单独只给带 $\gamma$ 的组合。为去掉 $\gamma$，注意在径向空间上已知整个图为
$$
       \|M d f\|^2
           =\int (|d'|^2-z|d|^2)p\,dr+(S_z/P_z)|d(0)|^2 .
$$
参考模型有相同 $p$ 和同一型域，常数改为 $S_z^{\rm ref}/P_z^{\rm ref}$。这点由参考单因子质量型及[一阶反演稿末节](line.md#纯幂曲线)的原函数完备性给出。两边在 $d(0)=1$ 的质量平方型下确界都为零。对实际切线，全部 $U_s$ 在径向空间内，取 $d f=S_z U_s/(\sqrt{P_z} S_s)$。其零端值为一。由 $\|M U_s\|^2\le S_s$ 及 $s\downarrow0$ 时 $S_s\to\infty$，缩放后平方范数至多 $S_z^2/(P_z S_s)\to0$。参考情形用同一计算。故两份常数相同，排除零端另加一份耦合。循环性按逆矩稿的 Volterra 论证，整份单磁空间与参考实现一致。于是 $\sqrt s\,\Lambda$ 在全部 $f_s$ 上的概率恒定且逆矩 (1) 的余阵为零。按[归一磁波 (5)](metric.md#一条切线的严格反向界)得整场尺度固定。反向用 t16w [固定点长度和伸缩](../../20261211-conformal-locality/light/fixed.md)，参考径向实现中两枚预解比正是 $a$，(1) 取等。零端 (2) 在参考径向实现用 (5) 即可，因为 $a_R U_z$ 在参考长度的 $[0,R]$ 上为常数，尾部导数平方积分至多为 $O(R^{2\delta-1})$。
