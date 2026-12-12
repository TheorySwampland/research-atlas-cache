# 紧质量带上联合角窗与单一 Mellin 相位的等价

**ising-05，Lacia，条件证明。** 以下为 Hilbert 空间上的直接估计。用于物理波时沿用 t16w [紧质量高自旋 (1)–(3)](../../20261211-conformal-locality/horizon/spin.md)的候选输入及标架。这里把[本端联合角窗 (2)](../sector/angular.md)相同形式的测试用于该端的紧质量波，并给出反向蕴含。只是对已消去换轴相位的单一波型作比较，没有把整个分位模型换成这类波。

## 三种测试

取 $I,J$ 为 $(0,\infty)$ 内的紧区间，内部空间 $\mathcal K$ 在质量 $M\in I$ 上直积分，重数任意。取 $F_R\in L^2(J,dq;\mathcal K)$，一致有界，补零到整条横频轴。记 $b,a>0$，$2ab=q^2+M^2$。采用 $db\,dq/b=da\,dq/a$ 及满足
$$
    N\big(\mathscr R(q) H(a,q)\big)
          = \mathscr R(q)\,i a\partial_q H(a,q)
$$
的标架酉 $\mathscr R$，它与质量强交换。此处 $N$ 即该式定义的自伴生成元，$U_t=e^{itN}$。给正紧带 $D\Subset(0,\infty)$ 内的 $\alpha\in L^2(D,db/b)$，补零后置
$$
                   V_R(\alpha)=\alpha(b)\mathscr R(q)F_R(q).
$$
$\|V_R(\alpha)\|=\|\alpha\|_2\|F_R\|_2$。下列三条等价，极限均在 $R\to\infty$。

1. 单一 Mellin 调制消失，
   $$
       \epsilon_R=\sup_{\tau\in\mathbb R}
         \left\|\int e^{i\tau\log(q^2+M^2)}F_R(q)\,dq\right\|
                                  \longrightarrow0 .                 \tag{1}
   $$
2. 任一 $D$ 及 $0<K<\infty$ 上的纵向二次单位球与定宽移动谱窗消失，
   $$
         \sup_{\nu\in\mathbb R,\ \|\alpha\|_2\le1}
                \|\mathbf1_{|N-\nu|\le K} V_R(\alpha)\|
                                  \longrightarrow0 .                 \tag{2}
   $$
3. 任一 $D$ 及有界开角段 $T$ 上的联合二次单位球消失，
   $$
       \sup_{\|h\|_{L^2(T\times D,dt\,db/b)}\le1}
              \left\|\int_T U_t V_R(h(t,\cdot))\,dt\right\|
                                  \longrightarrow0 .                 \tag{3}
   $$

关键是对任意波 $F_R$，无需 (1)，均有大中心的上盖
$$
    \sup_{\|\alpha\|_2\le1}\|\mathbf1_{|N-\nu|\le K}V_R(\alpha)\|
          \le C_{I,J,D}\sqrt K\,(|\nu|-K)^{-1/6}\,\|F_R\|_2
                            \qquad (|\nu|\ge K+1).                  \tag{4}
$$
上盖只用质量、横频与纵频各自的紧带和横频离零。在这个波型上，大中心的困难可独立去掉。

## 角与纵向的变换

记 $y=\log a,\ z=\log((q^2+M^2)/2)$，所以 $\log b=z-y$。$\mathcal K$ 的质量变量用 $\mu$ 及 $d\sigma(\mu)$ 表示。对每个 $\mu$，定义
$$
        Q_\mu(z)=\sqrt{2e^z-\mu^2},\qquad
        f_R(z,\mu)=Q_\mu'(z)F_R(Q_\mu(z),\mu).
$$
只在 $Q_\mu(z)\in J$ 的区间 $J_\mu$ 使用，区间外补零。$Q_\mu,Q_\mu'$ 一致有正上下界，$z$ 也在共同紧段上，故 $\|f_R\|_{L^2(dz;\mathcal K)}\asymp\|F_R\|_2$。对 $r\in L^2(\log D)$ 定义
$$
  (\mathcal T_{R,\lambda} r)(y,\mu)=
       \int e^{-i\lambda e^{-y}Q_\mu(z)}
                f_R(z,\mu)\, r(z-y)\,dz .                           \tag{5}
$$
$y$ 自动在固定紧段 $Y$。$r$ 为标量，不能按 $\mu$ 另选。

在 $a$ 标架，$U_t$ 把 $q$ 的函数变成 $q-at$ 处的值。作酉 Fourier 变换，相位 $e^{-i\xi q}$，令 $\lambda=a\xi$。记 $\widetilde h(\lambda,u)$ 是 $h(t,e^u)$ 关于 $t$ 的酉 Fourier 变换。先对光滑紧支 $h$ 作积分，再按二次范数延伸，得到
$$
 \left\|\int_T U_t V_R(h(t,\cdot))\,dt\right\|^2
       =\int_{\mathbb R}
            \|\mathcal T_{R,\lambda}\widetilde h(\lambda,\cdot)
                        \|^2_{L^2(e^{-y}dy;\mathcal K)}\,d\lambda .  \tag{6}
$$
确实 $q$ 的 Fourier 变换所带 $(2\pi)^{-1/2}$ 由 $t$ 积分抵消，$da\,d\xi/a=e^{-y}dy\,d\lambda$。同理取 $r(u)=\alpha(e^u)$ 有
$$
    \|\mathbf1_{|N-\nu|\le K}V_R(\alpha)\|^2
         =\frac1{2\pi}\int_{|\lambda+\nu|\le K}
            \|\mathcal T_{R,\lambda}r\|^2_{L^2(e^{-y}dy;\mathcal K)}
                                                             d\lambda .
                                                                    \tag{7}
$$
符号来自 $i a\partial_q$ 变为 $-a\xi$。以下以 $\|\mathcal T_{R,\lambda}\|$ 表上述两个标量到向量二次空间间的算子范数。

## 大中心的振荡界

对每个 $|\lambda|\ge1$ 有
$$
            \|\mathcal T_{R,\lambda}\|
                    \le C |\lambda|^{-1/6}\|F_R\|_2 .               \tag{8}
$$
先固定 $\mu$，省去下标。$Y$ 有界，输出可取 $dy$。与任意 $G\in L^2(Y;\mathcal K_\mu)$ 配对，令 $u=z-y$，在 $u$ 上用 Cauchy，平方至多为
$$
  \|r\|_2^2\int du
       \left|\int e^{-i\lambda e^{-y}Q(y+u)}
                    \langle G(y),f_R(y+u)\rangle\,dy\right|^2 .
$$
展开平方，另一套变量写成 $(z+s,y+s)$。除 $\|r\|_2^2$ 外余项为
$$
   \int ds\,dz\,dy\ e^{i\lambda e^{-y}\Delta_s Q(z)}
       \langle G(y),f_R(z)\rangle\,
          \overline{\langle G(y+s),f_R(z+s)\rangle},
      \qquad \Delta_s Q(z)= e^{-s}Q(z+s)-Q(z).
                                                                    \tag{9}
$$
可先用紧段上的有界简单波，以下上盖给所需延伸。取 $\rho=|\lambda|^{-1/3}$。当 $|s|\le\rho$，对 $z,y$ 分别 Cauchy，贡献至多 $2\rho\|G\|_2^2\|f_R\|_2^2$。

在其余部分，$z,z+s\in J_\mu$。此交集是区间，且
$$
    \partial_z\Delta_s Q(z)
               =e^z\left(\frac1{Q(z+s)}-\frac1{Q(z)}\right),
      \qquad |\partial_z\Delta_s Q(z)|\ge c|s|.
$$
把 $z$ 换成 $\Delta_s Q(z)$，把 $y$ 换成 $e^{-y}$，核即普通 Fourier 核。由 Plancherel，它从该 $z$ 段到 $Y$ 的二次算子范数至多 $C(|\lambda| |s|)^{-1/2}$。对 Hilbert 向量同样成立。将 (9) 的乘积写成 $G(y)\otimes\overline{G(y+s)}$ 与 $f_R(z)\otimes\overline{f_R(z+s)}$ 的配对，应用上述上盖，再对 $s$ 用 Cauchy。由于
$$
   \int\|G(\cdot)\otimes\overline{G(\cdot+s)}\|_2^2\,ds=\|G\|_2^4
$$
以及 $f_R$ 的同式，这部分至多 $C(|\lambda|\rho)^{-1/2}\|G\|_2^2\|f_R\|_2^2$。两部分均为 $O(|\lambda|^{-1/3})$ 乘同一上盖。开方后，以同一 $r$ 对 $\mu$ 积分平方，得到 (8) 与 (4)。无须质量测度有密度。

## 有界中心与反向蕴含

在 $|\lambda|\le L$ 上，(5) 的相位可一致逼近为固定有限项
$$
                 \sum_j d_j(\lambda,y,\mu)e^{i\tau_j z}
$$
且各 $d_j$ 有共同上盖。可先把 $Q_\mu(z)$ 延为 $\sqrt{\max(2e^z-\mu^2,0)}$，再在共同紧段上用连续分离变量逼近及 $z$ 上三角多项式逼近。若一致误差为 $\eta$，由 $z$ 上的 Cauchy 和 $Y$ 有界，算子范数误差至多 $C\eta\|F_R\|_2$。

对每一项，先不乘 $d_j$，即 $r$ 和 $e^{i\tau_j z} f_R(z)$ 的一次卷积，其中 $r$ 作反射。对 $\mu$ 一起取 Hilbert 值 Fourier 变换，按 (1) 有
$$
    \sup_{\tau}\left\|\int e^{i\tau z} f_R(z)\,dz\right\|_{\mathcal K}
                  =\epsilon_R .
$$
因此每项算子范数至多 $C_j\epsilon_R$。这里必须先合并 $\mu$ 的范数，再对 $\tau$ 取上确界。随后乘 $d_j(\lambda,y,\mu)$ 只付其上界。先用 (1) 再让 $\eta\downarrow0$，可知每个 $L$ 上 $\sup_{|\lambda|\le L}\|\mathcal T_{R,\lambda}\|\to0$。由 (8) 再令 $L\to\infty$，(6) 和 Plancherel 给 (3)。

由 (3) 得 (2) 时，取 $h(t,b)=h_0(t)e^{-i\nu t}\alpha(b)$，$h_0$ 为角段内支撑足够短的非负非零光滑窗，使其 Fourier 变换在 $[-K,K]$ 有模的正下界。由谱定理即可。

最后由 (2) 仅取 $\nu=0$。固定 $1\le a\le2$，选 $D$ 覆盖相应 $b$，取 $\alpha(b)=b^{i\tau}\mathbf1_D(b)$，范数与 $\tau$ 无关。则在该 $a$ 段上，消去换轴酉后的波为
$$
          (2a)^{-i\tau} e^{i\tau\log(q^2+M^2)}F_R(q).
$$
取 $K=2$ 得后半部关于 $q$ 的 Fourier 变换在 $|\xi|\le1$ 的二次范数一致趋零。因 $q$ 紧支和 $\|F_R\|_2$ 一致有界，Fourier 变换有一致 Lipschitz 上盖，故在 $\xi=0$ 也一致趋零。即 (1)。

## 对角频逃逸的含义

取 t16w 的 $F_R(q)=\sqrt R\,\chi(q)P_R Y_q^\natural$，其中 $P_R$ 限制正紧质量与 $cR\le|S|\le CR$，$0<c<C<\infty$。该端[紧质量角尾 (1)、(3)](../../20261211-conformal-locality/horizon/spin.md)给 (1) 和一致二次上盖，故有 (2)–(4)。在这个波型上，单独扩大相位为联合角与纵向二次球，无法进一步排除增长中的角谱带。对一般任意量子态、对允许逐质量另选的纵向幅或对跨越 $q=0$ 的窗，本页没有给出此等价。
