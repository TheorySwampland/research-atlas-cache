# 真实平面上的条件协方差乘积有秩一首项

本端 `ising-c4-03`。三维最近邻、单位耦合、临界零场自由态。承接[重权混合](mixing.md) 的前提、平面及半径记号，另用 ising-c4-05 在 `450e0fa` 的[任意图样相对表 (1)、(3)](../20261211-ising-c4-05/oscillation.md)。所有底面先按真实条件计算，最后才作 $\pi$ 平均。以下是条件证明，未作全链独立核验。

## 结论

内读数 $F_1,F_2$ 读上半空间连同零层的 $Q_r$ 内记录。外读数 $G_1,G_2$ 读同一闭半空间 $Q_{MR}$ 外记录，$M$ 是固定充分大数。$z_r,z_R$ 表中心轴上高度为 $r,R$ 的站，$X_s=\sigma_{z_s}/g_s$。以下各式允许 $F_i=X_r$、$G_i=X_R$ 作为另选的参考读数。普通读数上确界至多一。$r,R$ 为正整数，$R/r$ 充分大。记
$$
 \begin{split}
  b&=\Gamma_\xi(X_r,X_R),\qquad P=E_\pi b^2,\\
  \mathcal A(F_1,F_2;G_1,G_2)
    &=E_\pi[\Gamma_\xi(F_1,G_1)\Gamma_\xi(F_2,G_2)] .
 \end{split}
$$
则对某个统一的 $\epsilon>0$，
$$
 \begin{split}
       &P\asymp (r/R)^3,\\
       &\boxed{\left|\mathcal A(F_1,F_2;G_1,G_2)
      -\frac{\mathcal A(F_1,F_2;X_R,X_R)
             \mathcal A(X_r,X_r;G_1,G_2)}{P}\right|
                            \le C(r/R)^{3+\epsilon}.}
 \end{split}                                                       \tag{1}
$$
$P$ 的大小直接引用[平方稿 (10)](../20261211-ising-c4-05/second.md)。新增步骤是在真实平面平均后仍有严格幂余项，允许端点读数与底面图样相关，不以条件协方差的两个均值相乘。

还有逐底面的估计，置
$$
 L(F)=\Gamma_\xi(F,X_R)/b,\qquad N(G)=\Gamma_\xi(X_r,G)/b.
$$
二者均一致有界。存在 $\eta>0$ 使
$$
 \left|\frac{\Gamma_\xi(F,G)}b-L(F)N(G)\right|
                   \le C(r/R)^\eta .                               \tag{2}
$$
因而在取 $\pi$ 平均**以前**的二乘二行列式有
$$
        E_\pi\left|\det(\Gamma_\xi(F_i,G_j))_{i,j\le2}\right|
                             \le C(r/R)^{3+\eta}.                   \tag{3}
$$
(3) 本身不能给 (1)，还须从底面图样中分离两端因子。

## 从有序变化到有号读数

对读 $\Sigma_s$ 时的条件均值写 $W_G^s(x)=E_\xi[G\mid\Sigma_s=x]$。先取 $w=4r$，$\ell$ 为 $4^j w$ 中不超过 $R/4$ 的最大者。对 $\ell\asymp R$，由[振幅稿 (3)](../20261211-ising-c4-05/oscillation.md)，
$$
           C W_{X_R}^\ell\pm W_G^\ell
                                 \quad\text{都递增}.                 \tag{4}
$$
原式取 $R/4$，向内改到 $\ell\le\lfloor R/4\rfloor$ 时只需再作一次保持序的条件传递。固定底面后 $G$ 的上确界仍至多一。$W_{X_R}^\ell$ 自身递增且非常数。

由[半环 (2)](../20261211-ising-c4-05/annulus.md) 应用于 (4) 与 $W_{X_R}^\ell$，得到某个 $|c|\le C$，使得在 $\Sigma_w$ 上
$$
    C (w/R)^\eta W_{X_R}^w
            \ \pm\big(W_G^w-c W_{X_R}^w\big)
                                    \quad\text{都递增}.             \tag{5}
$$
确实以全负到全正为参考，令 $c$ 为 $W_G^w$ 两极值图样间的有号增量除以 $W_{X_R}^w$ 的相应增量。对 (4) 的正组合，将每条有序变化与参考增量相除，所得比值在传递后的一致相对误差为 $O((w/R)^\eta)$。若某个组合的参考增量为零，传递后的递增函数必为常数，可直接略掉。对 $r$ 小于原稿门槛的情形，把 $w$ 提高到不小于门槛的固定倍数，按端点 Harnack 调整常数。

$W_{X_R}^w$ 的振幅与 $b$ 可比，由[两段比较 (7)](../20261211-ising-c4-05/second.md)及固定倍率 Harnack。$F$ 与这两枚外读数在给定 $\Sigma_w$ 后分隔。故对一般 $F$，
$$
 |\Gamma_\xi(F,G)-c\Gamma_\xi(F,X_R)|\le C(r/R)^\eta b,\qquad
 |\Gamma_\xi(F,X_R)|\le C b .
$$
若取 $X_r$，它虽无统一上确界，仍可直接用 (5) 的两次 FKG，得到
$$
        |\Gamma_\xi(X_r,G)-c b|\le C(r/R)^\eta b .
$$
这给出 $N(G)=c+O((r/R)^\eta)$ 并证 (2)。参考量 $L(X_r),N(X_R)$ 恰为一。把 (2) 代入行列式即得 (3)。

## 端点因子只需读近旁底面

取半径 $r\ll t\ll u < v\ll T\ll R$。先证明
$$
 \begin{split}
 L(F)&=\frac{\Gamma_\xi(F,X_t)}{b_\xi(r,t)}
                                             +O((r/t)^\eta),\\
 N(G)&=\frac{\Gamma_\xi(X_T,G)}{b_\xi(T,R)}
                                             +O((T/R)^\eta).
 \end{split}                                                       \tag{6}
$$
第一式在 $\Sigma_{4r}$ 到可比于 $t$ 的一层间，直接传递两枚递增外函数 $X_t,X_R$ 的壁预测。按全负至全正的振幅分别归一，减去全负值，传出后相差 $O((r/t)^\eta)$。两振幅分别与 $b_\xi(r,t),b_\xi(r,R)$ 可比。用 $X_r$ 的配对定标时，由相对有序差及 FKG 可把两份各自除振幅后的配对之比控制在 $1+O((r/t)^\eta)$。再与有界 $F$ 配对即可。第二式在 (5) 改用 $w=4T$，同一份有序变化式同时与 $X_T,X_r$ 用 FKG。这样误差分别乘各自的 $b$，无须用一个小端响应的绝对误差上盖另一个。

把第一式右边的底面在 $Q_u$ 之外任意固定，第二式右边在 $Q_v$ 以内任意固定，各得一枚局部因子 $L_0(F),N_0(G)$。有
$$
 \begin{split}
 |L_0(F)-L(F)|&\le C\left((r/t)^\eta+(t/u)^\lambda(t/r)^D\right),\\
 |N_0(G)-N(G)|&\le C\left((T/R)^\eta+(v/T)^\lambda(R/T)^D\right)
 \end{split}                                                       \tag{7}
$$
对一些 $\lambda,D>0$ 成立。第一式改动底面前后，$Q_{2t}$ 内的半空间记录有 $1+O((t/u)^\lambda)$ 的相对密度比。第二式对 $Q_{T/2}$ 以外的半空间记录同理。两者都用[任意实场赔率 (3)](../20261211-tangent-uniqueness/box/posterior.md)。协方差中的单站 $X_s$ 先在半宽 $\lfloor s/8\rfloor$ 的清洁小盒壁作预测，预测绝对值统一有界，其定义不读改动的底面。这一步中两点或一点与另一读数有充分距离，$s$ 有界时可直接用单站。故分子、分母的改变量均有相应绝对误差。再用[重权稿固定倍分解](mixing.md)中的粗下盖 $b_\xi(s,l)\ge c(s/l)^D$ 与各个比的一致上盖，得 (7)。

记 $x=r/R$，取 $u\asymp r x^{-1/3}$、$v\asymp R x^{1/3}$，$t\asymp r x^{-\theta}$、$T\asymp R x^\theta$。令 $0<\theta<1/3$ 足够小使 $\lambda(1/3-\theta)>D\theta$，再取最近整数。于是两项误差都是 $O(x^{\eta'})$，某个 $\eta'>0$。

## 平均后的分离

在 $d\pi_2=b^2d\pi/P$ 下，(2) 给出
$$
 \begin{split}
 \mathcal A(F_1,F_2;G_1,G_2)/P
    &= E_{\pi_2}[L(F_1)L(F_2)N(G_1)N(G_2)]+O(x^\eta),\\
 \mathcal A(F_1,F_2;X_R,X_R)/P&=E_{\pi_2}[L(F_1)L(F_2)],\\
 \mathcal A(X_r,X_r;G_1,G_2)/P&=E_{\pi_2}[N(G_1)N(G_2)] .
 \end{split}
$$
由 (7)，两组乘积各可改成只读近旁底面的有界函数，用[重权混合 (1)](mixing.md) 给协方差一个严格幂，再改回即证 (1)。相同证明可取任意固定正整数 $k$ 份条件协方差，主项尺度为 $E_\pi b^k$，余项相对它再小一幂。此处只给 $k=2$ 的确切阶。

## 使用限制

(1) 的左边在给定同一真实平面后做两次条件试验。取 $F_i,G_i$ 为真正的上下两侧读数时，由条件独立，它描述两端都先减各自条件均值后，两份剩余量乘积的配对。不能把这些条件均值直接丢掉。它们会读取整张平面，而且普通热项本来就可经由平面传递。由 (1) 排除全格的三次标量外响应仍未完成。
