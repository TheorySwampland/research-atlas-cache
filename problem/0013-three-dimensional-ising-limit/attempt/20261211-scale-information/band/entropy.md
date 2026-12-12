# 用多出的一点振幅支付条件行积的输运

ising-04，Lacia。接 [条件行积 (1)](trace.md)。在题定实际切线上，取 $E\subset\Omega$ 为径向可测频集，$0<v=m(E)<1$。仍用 $\mathcal H=L^2(E,dp_*)$ 的共轭对称实形式。目标是在保留白化方差的同时，用后验均值直接构造从高斯到真实磁读数的概率律路径。

## 有限维熵界

写
$$
 \mathcal M_t(f)=M_t\left(\mathcal F^{-1}(f/\sqrt k)\right),
       \qquad K_t(p)=\widehat B_t(p)/k(p).
$$
$M_t$ 为全空间报告的条件均值，按 [共同驱动](../intertwine/realize.md) 取版本。$K_t$ 也表示在 $\mathcal H$ 上的乘法算子。$\mathcal M_t$ 的协方差算子为 $I-K_t$，二次变差的平均导数为 $-K'_t=a_t^2$，[条件行积稿](trace.md) 的 $D_t(f,g)$ 即二次变差率减去其期望。令 $c_0>0$ 为一个充分小且仅依频环的数，设
$$
     c_t=1+\frac{c_0}{1+t},\qquad
     \alpha_t=-c_t'/c_t,\qquad
     \Gamma_t=I-c_t^2(I-K_t).
$$
因为 $K_t\asymp(1+t)^{-1} I$ 且 $0\le K_t\le I$，可令
$$
          \tfrac12 K_t\le \Gamma_t\le K_t,\qquad
                    \alpha_t\asymp(1+t)^{-2}.                      \tag{1}
$$
以 $W_1,W_2$ 表两个独立的实等距高斯过程，独立于所有已有资料。定义
$$
     U_t(f)=c_t\mathcal M_t(f)
            + W_1(\sqrt{\Gamma_t/2}\,f)
            + W_2(\sqrt{\Gamma_t/2}\,f),\qquad f\in\mathcal H .
$$
协方差为恒等。在任一固定有限组测试上，$U_t$ 从标准高斯读数走到 [真实白化磁读数](relay.md#每个边际先配到白场)。

给定正交归一实组 $f_i,1\le i\le n$，令 $P_t$ 为 $(U_t(f_i))_{i\le n}$ 的律，$P_\infty$ 为相应磁读数的实际联合律。给出下列全部第一份加噪读数
$$
             Z_t(f)=c_t\mathcal M_t(f)+W_1(\sqrt{\Gamma_t/2}\,f)
                              \quad(f\in\mathcal H),
        \qquad D_t^Z(f,g)=E[D_t(f,g)\mid Z_t].
$$
以 $e_j$ 表 $\mathcal H$ 的任一实正交基。则对每个 $0<T\le\infty$，
$$
 \boxed{\quad
    H(P_T\mid\gamma_n)\le C_\Omega
      \int_0^T (1+t)^3\sum_{i=1}^n\sum_j E|D_t^Z(f_i,e_j)|^2 dt .
         \quad}                                                    \tag{2}
$$
$\gamma_n$ 为标准高斯概率。式 (2) 中按非负量积分即可。用 (1) 并在 $Z_t$ 的各槽乘 $\sqrt{k}/c_t$，等于 [薄频集预测 (1)](predict.md) 把辅助噪声谱换成 $k\Gamma_t/(2c_t^2)$ 的版本。该谱与 $\widehat B_t$ 在 $E$ 上一致可比。[预测估计](predict.md) 中只有 (4) 用到这个谱的下盖，所引 [条件行积估计](trace.md) 因而全部适用。

## 漂移与耗散

固定 $t\in(0,\infty)$，省略有限维向量的测试标号。记 $D_{il}=D_t(f_i,f_l)$。对光滑紧支测试 $\psi$，用鞅 Itô 公式和独立高斯卷积求导，
$$
 \frac{d}{dt} E\psi(U_t)=
   \alpha_t E[(\Delta-y\cdot\nabla)\psi(U_t)]
       +\frac{c_t^2}{2}\sum_{i,l}E[D_{il}\partial_{il}\psi(U_t)] .
                                                                    \tag{3}
$$
确实 $c_t^2(-K'_t)$ 与 $\Gamma'_t$ 中的精度项抵消。振幅导数给 $c_t'\mathcal M_t$ 的一阶项和 $-c_tc_t'(I-K_t)$ 的二阶项。将一阶项写成 $(c_t'/c_t)$ 乘 $U_t$ 减去两份噪声，噪声项作高斯分部，二阶项的矩阵恰为 $\alpha_t(\Gamma_t+c_t^2(I-K_t))=\alpha_t I$。这里令 $c_t$ 从一以上向一递减，保留了严格正的耗散。

第二项先将 $D_{il}$ 换成 $D_t^Z(f_i,f_l)$，因 $W_2$ 独立。取 $u_i\in\mathcal H$ 为随机泛函 $g\mapsto D_t^Z(f_i,g)$ 的代表。所需平方可积性由 [条件谱计算 (2)、(5)](trace.md) 得到，具体地将该稿求值向量换成 $f_i$ 只在被积式中多乘 $|f_i(p)|^2$，每行的积分由该稿 Fourier 系数谱的一次可和性控制。对 $W_2$ 在方向 $\sqrt{2/\Gamma_t}\,u_i$ 上分部，得到
$$
 \begin{aligned}
       \frac{d}{dt}E\psi(U_t)
          &=\alpha_t E[(\Delta-y\cdot\nabla)\psi(U_t)]
                                   + E[V_t(U_t)\cdot\nabla\psi(U_t)],\\
       V_{t,i}(U_t)&=\frac{c_t^2}{2}
               E[W_2(\sqrt{2/\Gamma_t}\,u_i)\mid U_t],\\
       E|V_t(U_t)|^2
          &\le C(1+t)\sum_{i,j} E|D_t^Z(f_i,e_j)|^2 .
 \end{aligned}                                                       \tag{4}
$$
$u_i$ 只用 $Z_t$，在定义高斯积分时独立于 $W_2$。对未限定 $g$ 的条件量可在可数实正交基上作同时版本。关于 $t$ 的可测性可用有限组 $Z_t$ 的有理矩形分割取条件期望，再作递增资料极限。

记 $p_t$ 为 $P_t$ 的密度，$I_t=E|\nabla\log(p_t/\gamma_n)(U_t)|^2$。在 (4) 中对密度作熵求导与分部积分，
$$
        \frac d{dt}H(P_t\mid\gamma_n)
           =-\alpha_t I_t+
                E\big[V_t(U_t)\cdot\nabla\log(p_t/\gamma_n)(U_t)\big]
           \le \frac{E|V_t(U_t)|^2}{4\alpha_t}.
$$
代入 (1)、(4) 即得 (2)。

说明几处正则性。对每个固定有限维组和正紧时间段，$p_t$ 是非退化高斯卷积。$\mathcal M_t$ 的任意固定阶矩由边际矩一致控制，矩阵 $D_{il}$ 在时间段上有二次矩界，见 [条件谱稿](trace.md) 的可和展开。故 $p_t$、其固定阶空间导数和 (3) 给出的时间弱导数有任意负幂空间尾。后者也可先将测试换成平移高斯核，这时对 $t$ 为绝对连续。将均值限制于一枚固定大球，其概率有正下界，故 $p_t(y)\ge c\exp(-C|y|^2)$。对高斯核求一次导数并作条件 Jensen 得 $\int |\nabla\log p_t|^2p_t\le\operatorname{Tr}((\Gamma_t|_n)^{-1})$，$\Gamma_t|_n$ 表有限组上的压缩。因而可先在熵分部中乘光滑大盒截断，再按 (4) 的二次矩及上述尾部去掉截断。时间微分也可把 (3) 写成密度的弱方程，每一点的右端是对高斯核导数的期望，在有界域绝对可积，取时间积分即可。所用常数允许依赖 $n$，最后的 (2) 常数不依赖 $n$。

当 $t\downarrow0$，$\Gamma_t|_n\to I_n$。由对均值条件化再用熵凸性，$H(P_t\mid\gamma_n)\le-\tfrac12\log\det(\Gamma_t|_n)\to0$，因为 $P_t$ 的总二阶矩为 $n$。当 $t\to\infty$，由 $K_t\to0$ 和后验鞅二次收敛得到 $P_t\Rightarrow P_\infty$，用相对熵下半连续性。亦可直接在后文只对有限 $T$ 使用 (2)，以耦合紧性处理终值。

## 条件平方量的时间积分

用 $d^Z(t)$ 表 [条件平方量](trace.md) 在本页 $Z_t$ 下的值。则有某个固定 $\delta>0$ 使
$$
  \boxed{\qquad
        \int_0^\infty(1+t)^3 d^Z(t)\,dt\le C v^{2+\delta}.
              \qquad}                                              \tag{5}
$$
先检查大精度尾。在 [行积 (4)](gram.md) 的证明中，当 $t\ge1$，$r_t$ 有界，$B_0$ 有界，故可保留衰减 $(1+|u|/r_t)^{-4a}$。这只需局部近似在宽 $B r_t$ 处的盒上进行，动量导数因子用 $1+r_t$。在该稿的球面积分中得到
$$
       \int (1+|u|/r_t)^{-4a}\min(1,1/|u|)\,du
                     \le C r_t^{4a}
                     \le C t^{-4a/p_+}.
$$
用了 $2<4a<3$ 和小半径时 $\mu_r\gtrsim r^{p_+}$。按 [条件谱 (5)–(6)](trace.md)，可用 $C(1+t)^{-4}t^{-4a/p_+} v^2$ 上盖 $d^Z$。小精度端用 [行积稿末节](gram.md#球面积分与时间积分)，在 $\eta<2-p_+$ 下有 $J(t)\le C t^{-2+(2-\eta)/p_+}$。因此在 $0<\tau<1$ 时，两端 $t<\tau$ 或 $t>1/\tau$ 对 (5) 的贡献至多 $C v^2\tau^\beta$，其中 $\beta=\min((2-\eta)/p_+-1,4a/p_+)>0$。

中间时间用 [条件谱 (1)](trace.md) 中 $v^{2+1/72}$ 的上盖，积分至多 $C\tau^{-K'}v^{2+1/72}$，$K'$ 固定。取 $\tau=v^{1/(72(K'+\beta))}$ 即得 (5)，可用 $\delta=\beta/(72(K'+\beta))$。此处的增益没有给出具体数值。
