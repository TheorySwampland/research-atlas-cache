# 角度和直长可以在原格极限之后再缩小

接[补齐圆弧 (1)–(8)](shoulder.md)、[两翼四熵式 (1)–(4)](wing.md)及[变长表第 3–4 节](../../20261214-fixed-point-subtraction/work/vary.md)的候选前件。本页的长度表不依赖 $t$。这使先固定全部物理长度比例再送格距到零成为可能。取等列的直臂、圆弧与条件量恢复仍要依赖同题其它尝试。这里不用原格 $y$ 有界。

## 结论

仍取 $r=e^t$，$u$ 为直长与半径比，$j_v(t)=rF'_{r,+}(vr)$，$x(t)=r i_{\rm lat}(2r)$。记
$$
  \begin{split}
   H(t)&=B(t)+2\pi\langle M(r,ur)\rangle,\qquad
       B(t)=s_{\rm disk}(r)-a_{\rm len}r,\\
   J(t)&=\langle j_\Lambda(t)\rangle,\qquad
   S(t)=\left\langle\int_\sigma^{\pi/2} Z_\Lambda(t,\theta)\,d\theta
            \right\rangle,\qquad
   P(t)=\langle P_0(r,ur)\rangle .
  \end{split}
$$
$M$ 是未改形的原圆头条一端半条直边的首矩。尖括号为下文的概率表。令 $k=k_\alpha$ 为归一的 $(2\cosh t)^{-\alpha}$，$0<\alpha<1/2$。表参数 $\varepsilon_0>0$ 可任意减小，使
$$
 \boxed{\quad
       (k*H)' \ \ge\
         \pi k*(J-x)+\tfrac{\pi}{2} k*S+2\pi k*P
                       -\varepsilon_0(1+k*J).
       \quad}                                                       \tag{1}
$$
在 $t$ 的固定初段可用直扫原定义。若只取足够晚的 $t$，可加趋零的截尾误差。$S,P$ 均非负。未卷积时，任一晚期单位段 $I$ 上的光滑非负紧支测试 $\psi$，在右边的前三个卷积去掉后，误差至多
$$
              \varepsilon_0\|\psi\|_{C^2}\int_{I^+}(1+J+S)\,dt .   \tag{2}
$$
这里 $I^+$ 是同一个固定的扩张，$\varepsilon_0$ 可预先再取小。保留 $S$ 时以 (2) 的形式在单位段使用。下面同时给出 (1) 和 (2)。

## 概率表

取 $p>0$ 很小，$0<\gamma<p/20$。选角度上端 $D<10^{-2}$，以及
$$
   0<\epsilon<D^2/10^4,\qquad
   0<\Lambda_0<10^{-4}D^2 .
$$
在 $(0,1)$ 上独立取 $z,w$，密度分别正比于 $z^{p-1}\eta(z), w^{\gamma-1}\eta(w)$。$\eta$ 是在 $(0,1/2]$ 为一、在 $[3/4,1)$ 为零的固定光滑非增截断。另取 $1/2<q<1$ 的固定光滑紧支概率密度。置
$$
       \sigma=Dz,\qquad \Lambda=\Lambda_0 z^3 w,\qquad
       \tau=\Lambda/100,\qquad u=\epsilon z^2\Lambda q .             \tag{3}
$$
取 $\epsilon^{-\gamma}\le2$，$\Lambda_0/\gamma\le1$，可在选择 $p,D,\epsilon$ 后先取 $\gamma$ 再取 $\Lambda_0$。每份表都是物理比例的固定分布，包括接近零的部分。极限时再令 $p,D,\Lambda_0/\gamma$ 趋零。

在 $(\sigma,\Lambda,u)$ 上推前得密度 $\nu$ 和测度 $\mu$，用[补齐 (6)](shoulder.md)的 $\mu_1$。以下也允许用
$$
    d\mu_2=(\nu+\sigma|\partial_\sigma\nu|
                   +u|\partial_u\nu|)\,d\sigma\,d\Lambda\,du .
$$
全部是对其余两坐标固定的偏导。换回 $z,w,q$ 时，$\sigma\partial_\sigma$ 对拉回的函数是 $z\partial_z-3w\partial_w-2q\partial_q$，$u\partial_u=q\partial_q$。Jacobian 在对数坐标中为一。故 $\mu_2$ 拉回后有统一上盖
$$
            C p z^{p-1}\gamma w^{\gamma-1}\,dz\,dw\,dq .
                                                                    \tag{4}
$$
$q$ 始终在 $[1/2,1]$。下端可先把三个密度中的幂权各乘逐渐移到零的光滑下截断，导数乘本坐标一致有界。对固定时间紧段，未扰动单根有维数上盖，$M\le C l^2$。后文的 $(u/\sigma\tau) W_\sigma$ 也可按 (4) 下的角估计控制。因此可先在紧表去扰动，再去下截断。保留 $P$ 可用单调下截断及正分布的穷尽。

## 长度读数

有绝对常数 $C_2$，使
$$
 \begin{split}
       \int j_u\,d\mu_2+\int j_\Lambda\,d\mu_2
                  &\le C_2 J,\\
       F_r(\Lambda_0 r)&\le C_2(\Lambda_0/\gamma) J,\qquad
       F_r(Cr)\le C_2(1+C)J .                                      \tag{5}
 \end{split}
$$
最后一式允许 $C$ 为两翼稿所取固定常数。具体在 $(0,\Lambda_0)$ 上先取单独的幂密度
$\gamma v^{\gamma-1}/\Lambda_0^\gamma$。它的 $j_v$ 积分至多 $J$，因为去掉高端截断、去掉 $z^3$ 的缩小均使长度随机增大，$j_v$ 非增。在 (4) 下给定 $z,q$，把 $w$ 换为 $u$，只须多付 $(\epsilon z^5q)^{-\gamma}$。对 $z$ 平均至多付 $C p/(p-5\gamma)$，证明第一式，$\Lambda$ 更直接。对普通积分 $\int_0^{\Lambda_0} j_v\,dv$ 用上述幂密度在右端的最小值。剩余的 $\int_{\Lambda_0}^C j_v\,dv$ 用 $j_{\Lambda_0}\le J$。这证明 (5)。

在[补齐 (6)](shoulder.md)留下的 $l^2 f_{rl}$，用 $v(t,u)=j_u(t)-x(t)$ 有
$$
                   l^2 f_{rl}=u^2(\dot v-v-u v_u).
$$
在 $\psi$ 上按 $t$ 分部一次，在表上按 $u$ 分部一次。对固定参数先在开区间作分布运算即可。由 (4)–(5) 得
$$
   \left|\int\psi\langle l^2 f_{rl}\rangle dt\right|
        \le C\Lambda_0^2\|\psi\|_{C^1}\int_I(1+J)\,dt .              \tag{6}
$$
没有使用 $j_{0+}$ 的上盖来积误差。

## 用余下的帽角付费

(3) 保证 $u/(\sigma\tau)\le \sigma/100$。故补齐稿 (6)–(7) 的误差合计，除 (6) 的长度项外，可由下式乘 $C\|\psi\|_{C^1}$ 上盖，
$$
     \int_{I^+}\int\left[
           \sigma W_\sigma(t)
             +\int_0^\sigma (\theta/\sigma) Z_C(t,\theta)d\theta
                       \right]d\mu_2\,dt .                          \tag{7}
$$
$C$ 在 $Z_C$ 的下标中只表示固定的整臂上界。令
$$
        m_D(\theta)=\min(1,(\theta/D)^p).
$$
对任一 $\theta>0$，由 (4) 直接积分，
$$
 \int\left[
    \frac{\sigma}{\theta}\mathbf 1_{\{c\sigma\le\theta\}}
      +\frac{\theta}{\sigma}\mathbf 1_{\{\theta\le\sigma\}}
                    \right]d\mu_2
                           \le C_c p\,m_D(\theta) .                 \tag{8}
$$
例如第一项的 $z$ 积分上端是 $\min(1,\theta/(cD))$，第二项的下端是 $\theta/D$，分别用 $1/(1+p)$ 与 $1/(1-p)$。同时 $\mu\{\sigma\le\theta\}\ge m_D(\theta)$，因高端截断向小角移动概率质量。故
$$
 \begin{split}
      \int_0^{\pi/2} m_D Z_C\,d\theta
       &\le\left\langle\int_\sigma^{\pi/2} Z_C\,d\theta\right\rangle\\
       &\le S+\langle j_\Lambda-j_C\rangle\le S+J .                \tag{9}
 \end{split}
$$
第二行使用 $Z_C\ge Z_\Lambda$ 和两翼稿 (1)。特别 (9) 对 $\sigma,\Lambda$ 的关联没有独立性要求。结合 (2) 中使用的 $W_\sigma$ 定义、(5)、(8)–(9)，(7) 至多是
$$
          C\int_{I^+}\{D(1+J)+p(S+J)\}\,dt .                       \tag{10}
$$

[补齐稿 (8)](shoulder.md)的主损失为 $\pi\langle\int_0^\sigma Z_\Lambda\rangle=\pi(y-J-S)$。用 (6)、(10)，得到 (2)，其中可保留 $\pi S$ 全部。取固定光滑的单位段分割，将 $\psi$ 改为 $k(t_0-\,\cdot\,)$ 乘各分割函数。由于 $k$ 及其头两阶导数在统一扩张上由常数倍的同一核上盖，所有误差之和至多
$$
          C(D+p+\Lambda_0^2)\,[1+k*(J+S)(t_0)] .
$$
先取 $p,D$ 小，再按所述次序取余下参数，就得到 (1)。可先只用有限个测试再扩大。$J,S\le y$ 由两翼稿 (1)，$y$ 在长期积分中至多线性增长。$M$ 有[半盘 (1)](../../20261214-fixed-point-subtraction/work/half.md)的对数多项式上盖。故截尾正当，$P$ 用非负性。

## 取等的含义

取任意一系列按上文趋小的表，以及任意 $t_j\to\infty$。下式中的每个量用第 $j$ 份表。则
$$
       \liminf_j(k*H)'(t_j)\ge0 .                                  \tag{11}
$$
若归一磁律到固定集有统一正距，下极限严格为正。若导数趋零且磁律趋 $Q$，则 $Q$ 伸缩固定，且
$$
 \begin{split}
 k*(S+P)(t_j)&\longrightarrow0,\\
 \int k(t_j-t)\Big[ |x(t)-i_Q(2)|
           +\langle|j_\Lambda(t)-i_Q(2)|\rangle
           +F_{\exp t}(\Lambda_0\exp t)\Big]\,dt&\longrightarrow0 .
                                                                    \tag{12}
 \end{split}
$$
确实只须沿导数有上盖的子列工作。由 (1) 先得 $k*(J+S+P)(t_j)$ 有界，由 (5) 及 $\Lambda_0/\gamma\to0$ 得到 $F_{\exp t}(\Lambda_0\exp t)$ 的消失。按[变长表第 3 节](../../20261214-fixed-point-subtraction/work/vary.md)的证明，用 $j_{\Lambda_0}\le J$ 作割线下盖，便有
$$
    \liminf k*(J-x)(t_j)
         \ge\int k(v)\,[ e^v c_{\exp v}(X)-i_{\sigma_v X}(2)]\,dv
         \ge 0
$$
于任一磁律极限 $X$。这里 $\sigma_v$ 在下标中指磁律的伸缩流。相同的取等及负部控制给 (11)–(12)。[变长表第 4 节](../../20261214-fixed-point-subtraction/work/vary.md)的有限直臂与后续整翼恢复仍可使用。

特别有 $k*(J-j_{\Lambda_0})(t_j)\to0$。按 (5) 的同一证明作用在长度非增的 $j_v-j_{\Lambda_0}$ 上，(12) 也给 $j_u$ 的相同取等，以及 $\int(j_u-j_{\Lambda_0})\,d\mu_2$ 在该卷积下趋零。由 (2) 对两侧测试和取等，由[对数长度表 (8)](../../20261214-fixed-point-subtraction/work/logtable.md)中核尾原函数的证明，得到
$$
               H(t_j+\cdot)-(k*H)(t_j)\longrightarrow0
                         \quad\text{于紧段光滑测试}.               \tag{13}
$$
这里先用非负测试得局部导数下极限非负，再以 $Ck\pm\varphi$ 为非负测试逼出导数趋零。$k$ 两尾上同积分函数之差的原函数仍可用常数倍的 $k$ 支配，(2) 也可对其作分割。因而 (13) 比较的是同一张长度分布下的势。

**范围。** (11)–(13) 本身没有识别 $k*H$ 的绝对值。表的好处在于每张表都可在固定的正物理长度比例上运算，\(\Lambda_0\) 可以在格距极限后再缩小。取等列上能否由同一固定场确定端值，以及怎样把取表顺序接到排除反复偏离的论证，仍须另行处理。
