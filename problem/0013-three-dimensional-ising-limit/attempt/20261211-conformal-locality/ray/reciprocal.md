# 两个剪切行的有号质量密度与倒数关系

Lacia。题定最近邻模型。采用[扣除尺度谱 (1)–(3)](polar.md)、[一阶图 (1)](transfer.md)、[复参数 (1)–(7)](complex.md)、03 [质量反演 (1)–(6)][mass]、[实轴参照 (1)–(5)][profile]和候选上游。仍用可无穷的回归测度 $m$。在本页用 $\lambda$ 表示对数质量，$u=e^\lambda$，$\Lambda$ 保留为真长度。

## 结论

取 $f_+,f_-$ 为扣除稿的两种平均。定义
$$
   f^{\rm e}=(f_++f_-)/2,\qquad
   f^{\rm o}=(f_+-f_-)/2 ,
$$
并记两个带边读数为
$$
 \begin{aligned}
   \mathcal D_t f(\lambda)&=
       \frac{f(\lambda+i\pi/2)+f(\lambda-i\pi/2)}{\pi},\\
   \mathcal D_w f(\lambda)&=
       \frac{f(\lambda+i\pi/2)-f(\lambda-i\pi/2)}{i\pi}.
 \end{aligned}
$$
下标 $t,w$ 表两剪切行。参照函数取
$$
 \begin{aligned}
    f^{\rm e}_{*,X}(\log p)
       &=-\frac p{(1+p)^2}+\frac{2j(X)p^2(1-p)^2}{(1+p)^6},\\
    f^{\rm o}_{*,X}(\log p)
       &=-\frac{2j(X)p^2(1-p)^2}{(1+p)^6}.
 \end{aligned}
$$
分别将 $R_t=\mathcal D_t f^{\rm e},\,R_w=\mathcal D_w f^{\rm o}$，以及使用相同两式所得 $R_{t,*,X},R_{w,*,X}$ 乘 $e^{-\lambda}d\lambda$，按 $u=e^\lambda$ 推前为 $\Phi_t,\Phi_w,\Phi_{t,*,X},\Phi_{w,*,X}$。则对 $i=t,w$，任意 $\psi\in C_c^\infty(0,\infty)$，
$$
 \boxed{\qquad
      \int \psi(u)\,d\Phi_i(u)
       =\int\left[
            c_X(\nu(1)J_i\psi)
                   -\int\psi(u)\,d\Phi_{i,*,X}(u)
                \right] dm(X).
 \qquad}                                                           \tag{1}
$$
右侧只对括号整体作中心积分，绝对可积。$R_i$ 在某个开带 $|\Im\lambda|<\epsilon$ 内全纯，且
$$
 \boxed{\qquad
   R_t(-\lambda)=R_t(\lambda),\quad R_w(-\lambda)=-R_w(\lambda),
   \qquad |R_i(\lambda)|\le C e^{-(1+\epsilon)|\Re\lambda|}.
 \qquad}                                                           \tag{2}
$$
特别两份有号实测度都有超过二阶的绝对矩和小的负阶绝对矩。以 $p>0$ 写，
$$
 \begin{aligned}
    f^{\rm e}(\log p)&=\int\frac{pu^2}{u^2+p^2}\,d\Phi_t(u),
       & f^{\rm o}(\log p)&=\int\frac{p^2 u}{u^2+p^2}\,d\Phi_w(u),\\
       \int d\Phi_t&=\int u^2\,d\Phi_t=A ,
       & \int u\,d\Phi_w&=0,\qquad
          \int d\Phi_w=-\int u^2\,d\Phi_w .
 \end{aligned}                                                       \tag{3}
$$
$A=\int(1+d_X(1))dm$。尤其 03 的迹测度 $\Phi$ 满足 $\int d(\Phi_t+\Phi/2)=0$。式 (2) 没有给出 $\Phi$ 本身的倒数关系。

## 两个带边的额外衰减

先把扣除稿 (2) 的实端主项延至每条严格内带 $|\Im t|\le\pi/2-b$。取 $t=s+i\tau,\ s\ge0$，按换单位在 $u=e^{-s},v=e^{i\tau}$ 上读 $f_\sigma(t)$。这由平均的实轴等式、扣除稿 (3) 及唯一性成立。对每条切线有
$$
 (F_X-F_{*,X})(\sigma u,v)
        =\tfrac12 c_X(\Lambda^2 Z_v)+v^{-2}+O_b(u^{\eta_0}).
$$
用[比值稿 (2)](ratio.md)配复指数长度尾，$\eta_0>0$ 与 $b$ 无关。两边在 $m$ 积分前另有 $C_{b,\rho}P^\rho$ 的上盖，取固定 $\theta<\rho<1$。首项中心积分是 $A/v^2$，因为乘 $v^2$ 后在实轴恒为 $A$，且在右半面全纯。误差用 $\theta/\rho$ 次幂支付中心积分。故某 $\eta>0$ 与 $b$ 无关，
$$
       f_\sigma(s+i\tau)=A e^{-s-i\tau}+O_b(e^{-(1+\eta)s}).
                                                                    \tag{4}
$$
由偶性处理 $s\le0$。另一方面[扣除稿 (1)](polar.md)在更大的闭带 $|\Im t|\le\pi/2+c$ 给统一有界性。对 $s\ge0$ 将 $f_\sigma(t)-Ae^{-t}$ 乘 $e^{(t-s)^2}$，在 $\pi/2-b,\pi/2+c$ 两条线上应用三线。第一边用 (4)，其负实部半线有高斯压制，故保留 $e^{-(1+\eta)s}$；另一边为常数上盖。先固定 $c$ 再取 $b$ 充分小，因 $(1+\eta)c/(c+b)>1$，在 $\pi/2$ 附近仍有超过一次的指数。下边同理。在两个读数中主项分别因余弦零点、两符号相减而消失，遂得 (2)。参照函数同样成立，直接用显式式子即可。

## 真实质量行的辨认

为在开质量轴恢复原来的测试，先核对靠近纯虚频率时可用的共同上盖。$p$ 在模长正紧段内，$\Re p=d\downarrow0$，有
$$
       |F_X(\sigma,p)-F_{*,X}(\sigma,p)|
                     \le C_\rho d^{-N_\rho}P^\rho .                 \tag{5}
$$
说明[扣除稿 (3)](polar.md)的常数。双字符图 (5) 中取 $s=d/2$，按实轴的换单位，一阶图费用至多 $C d^{-N}P$，包括将 $a(s)$ 换成 $a(1)$。指数窗与质量预解在离边距离 $d/2$ 只付固定幂。故[复三槽稿](complex.md)的 (2)–(5) 在所用复参数上都只付固定幂，长端按 $e^{-c d l}$ 求和，Cauchy 取半径 $c d$。在该稿最后的积分路径，$\beta=1,\gamma=d/3$，目标 $\alpha=p-d/3$。对充分小的 $d$，$|\Im\alpha|$ 有正下盖。从固定实 $A_0=6$ 先竖直再水平到目标，$S,T_1,T_2$ 的模全有正下盖。实起点允许一枚外槽趋零，初值用 03 实轴参照 (4)，有理差把 $M^2$ 先对小分母约一次，除 $\gamma$ 只损一幂。于是 (6) 的一次项系数一致有界，非齐次项的固定幂损失保持为固定幂。两外槽同和替换和扣除稿 (3) 的最后配对仍只付固定幂。中途如用到插值，可先取略大的 $\rho'<1$。由此得 (5)。
依 (5)，对紧支光滑对数窗，中心积分与此处的带边分布取值可交换。具体在带边的小矩形内，取窗的几乎全纯延拓 $\sum_{j=0}^{N+1}(iy)^j\psi^{(j)}(x)/j!$ 乘高度平台，$y$ 从被测试的平行线起算，朝带内取值。其 $\bar\partial$ 在该线消至 $N+1$ 阶。用 Green 公式移回带内，若所移距离到原边为 $d$，面积项在靠测试线处由 $C P^\rho |y|^{N+1}(d+|y|)^{-N}$ 控制。取 $N$ 不小于 (5) 的次数即可用支配收敛。上下两边分别应用，实轴扣除参照后才用此论证。

现在固定 $X$。横反射和 $Z_p$ 的定义表明，在未扣参照时
$$
 \begin{aligned}
   \tfrac p2\sum_{\sigma=\pm1}F_X(\sigma,p)
           &=c_X\big(\nu(1) J_t[p M^2/(M^2+p^2)]\big),\\
   \tfrac p2\sum_{\sigma=\pm1}\sigma F_X(\sigma,p)
           &=c_X\big(\nu(1) J_w[p^2 M/(M^2+p^2)]\big).
 \end{aligned}                                                       \tag{6}
$$
第一行在正长度用 $Z$，不把 $J_t1$ 作为普通向量。写 $p=e^t$，两质量函数依次为 $M k(t-\log M),M l(t-\log M)$，其中
$$
                k(t)=\frac1{2\cosh t},\qquad
                l(t)=\frac{1+\tanh t}{2}.
$$
在分布意义有 $\mathcal D_t k=\delta_0,\ \mathcal D_w l=\delta_0$，均从开带内取值。确实 $k$ 在上、下边的主部分别为 $1/(2i t)$ 和 $-1/(2i t)$，两边取极限时分别读 $t-i0,t+i0$，正规部分相消。$l$ 的两边正规部分相同，极部的留数均为 $1/2$，取差即得。

为与 (6) 的长度配对交换，先用紧支对数测试。对任一紧质量段，两个卷积后的窗随内带趋边在任意固定阶光滑范数收敛，因分布边值可对测试的平移和导数一致使用。其外，在 $M\asymp L$ 的重标紧环，第一行质量窗的小端为 $O(L^2)$、大端为 $O(1)$，第二行为 $O(L)$、$O(L^{-1})$，任意固定次 Euler 导数同界。在两种标签 $i$ 上均有
$$
        |c_X(\nu(1)J_i\chi(M/L))|
                 \le C\min(1,L^{-2})\|\chi\|_{C^N}
                    \quad(\operatorname{supp}\chi\subset[1/2,2]).
$$
这是 03 [紧质量窗 (3)–(4)][band]的逐条版本。$J_t$ 和 $J_\ell$ 同样用积分零的余弦原像，$J_w$ 用正弦原像，在 $L=1$ 有任意长度逆幂尾，换单位后再付 $\min(2,\Lambda^2/(2L^2))$。此上盖在 $c_X$ 的长度环取绝对值再求和时也成立。故上述二幂和一致收敛。第一行的大质量常项可用偶紧平台趋于一恢复，证明与 03 质量反演 (4) 后相同，在正长度输出 $Z$。于是对测试 $e^{-\lambda}\psi(e^\lambda)$ 取带边，两个未扣项各给 $c_X(\nu(1)J_i\psi)$。参照项直接全纯，合并后用 (5) 积分得 (1)。

最后 $\widehat k(\xi)=\pi/(2\cosh(\pi\xi/2))$，
$\widehat{l'}(\xi)=\pi\xi/(2\sinh(\pi\xi/2))$，可用 $u=e^{2t}$ 作 Beta 积分。带边移线给 $\widehat R_t=(2/\pi)\cosh(\pi\xi/2)\widehat f^{\rm e}$，
$\widehat R_w=(2i/\pi)\sinh(\pi\xi/2)\widehat f^{\rm o}$。故
$k*R_t=f^{\rm e}$，$l'*R_w=(f^{\rm o})'$。后一式在 $-\infty$ 取原函数，得 $l*R_w=f^{\rm o}$。换质量变量即为 (3) 第一行。由 (4) 和 (2) 用支配收敛取偶行的大小两端，奇行用 $R_w$ 奇性，得到全部和式。

[mass]: ../../20261211-ising-c4-03-even-channel/ray/mass.md
[profile]: ../../20261211-ising-c4-03-even-channel/ray/profile.md
[band]: ../../20261211-ising-c4-03-even-channel/ray/band.md
