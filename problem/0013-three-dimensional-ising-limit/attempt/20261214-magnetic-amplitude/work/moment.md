# 从一只盒的高阶矩直接读出纯幂振幅

用[两长度压强 (1)–(4)](bulk.md)。记 $N=L^3$，$M_L=S_L/N$ 是一盒自旋的平均，$T_r=r^3 g_r$，$g_r^2=G(r)$。取 $q=q_L\to\infty$，允许任意正实数，只要求 $q/N\to0$。再取 $r$ 使 $q/(L/r)^3\to\lambda\in(0,\infty)$。例如 $r=\lfloor L q^{-1/3}\rfloor$ 总可以用，$\lambda=1$。

## 正常数和乘法精度

令 $h$ 是 $h\Psi_L'(h)=q$ 的唯一正解，记 $s_\lambda=(\lambda/(\alpha P))^{1/\alpha}$。则
$$
  \boxed{\begin{aligned}
       h T_r&\longrightarrow s_\lambda,\\
       E_0 |S_L|^q
             &\sim \frac{2}{\sqrt\alpha}
                        e^{\Psi_L(h)}\left(\frac{q}{e h}\right)^q,\\
       \frac{\|M_L\|_q}{g_r}
             &\longrightarrow C_\lambda
                  =(\alpha P)^{1/\alpha}
                       e^{1/\alpha-1}\lambda^{1-1/\alpha} .
  \end{aligned}}                                                     \tag{1}
$$
第二式不在指数中替换真实磁压。证明第一式只需用压强导数在 $s_\lambda$ 两侧挤压，左端关于 $h$ 严格增。由翻号对称，对 $Z=h S_L/q$，
$$
    E_0|S_L|^q
        =2 e^{\Psi_L(h)}
              \left(\frac{q}{e h}\right)^q
        E_h\left[\mathbf1_{Z>0}
                           e^{-q(Z-1-\log Z)}\right] .
$$
括号内变量在 $Z\le0$ 按零定义，取值不超过一。$\sqrt q(Z-1)$ 趋于方差 $\alpha-1$ 的中心高斯，故右端期望趋于 $1/\sqrt\alpha$。再用 $\Psi_L(h)/q\to1/\alpha$ 取 $q$ 次根即得第三式。

## 正好取体积平方根

取 $q=\sqrt N$ 或离它最近的正偶数，令 $D_Q=\|Q(\mathbf1_{[0,1]^3})\|_2$。则
$$
   \boxed{\displaystyle
     \frac{\|M_L\|_{q}}{\sqrt{\|M_L\|_2}}
               \sim\frac{C_1}{\sqrt{D_Q}}
                      \left(\frac{G(\sqrt L)^2}{G(L)}\right)^{1/4}.} \tag{2}
$$
特别左边只用**同一只盒、同一随机变量的两个矩**。由[扩充极限 (9)](limit.md)的额外候选输入，左边在扩充非负轴有极限。若 $A=\lim R^\Delta g_R$，则该极限是 $C_1\sqrt{A/D_Q}$，包括零和无穷。故在任意稀疏列上，两个矩的比有正有限双侧界就足够。没有用到 $\Delta$ 的数值，亦无须量相隔 $L$ 的两点。

若不用高阶矩，也可只量盒平均超过其标准差平方根的概率。令
$$
    I(x)=\sup_{s\ge0}\{s x-Ps^\alpha\}
          =\tfrac{\alpha-1}{\alpha}
                        (\alpha P)^{-1/(\alpha-1)}
                         x^{\alpha/(\alpha-1)}\quad(x\ge0).
$$
则在同一组前件下
$$
   \boxed{\displaystyle
         \frac{-\log\Pr_0(M_L\ge\sqrt{\|M_L\|_2})}{\sqrt N}
                   \longrightarrow I(\sqrt{D_Q/A}).}              \tag{3}
$$
约定 $I(+\infty)=+\infty$。证明取 $r=\lfloor\sqrt L\rfloor$，$K\sim\sqrt N$。任意固定 $x>0$ 有 $-K^{-1}\log\Pr_0(M_L\ge xg_r)\to I(x)$。上尾概率的上界用指数矩。下界在均值趋于 $x+\epsilon$ 倍 $g_r$ 的倾斜律下只读 $[x,x+2\epsilon]g_r$，由[压强 (4)](bulk.md)这段概率趋一，最后送 $\epsilon\downarrow0$。而 $\sqrt{\|M_L\|_2}/g_r\to\sqrt{D_Q/A}$，故由单调夹逼得 (3)，端点用任意正 $x$ 同样成立。

以上比较也可把 $q$ 改为 $N^{1-\theta}$，$0<\theta<1$ 固定，(2) 的分母改为 $\|M_L\|_2^\theta$。用[平方半径稿的一般倍率](limit.md)得扩充极限 $C_1 A^{1-\theta}/D_Q^\theta$。这些式子没有证明真实中间矩与两端几何平均可比。
