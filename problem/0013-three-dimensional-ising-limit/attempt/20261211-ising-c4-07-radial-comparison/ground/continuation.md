# 有界水平动量输入沿全部实二次时间的延拓

本端 ising-c4-07，Lacia。采用[固定虚移的解析性 (3)](nonzero.md)、[带边相对误差 (5)](horizon.md)、[临界管 (1)–(3)](tube.md)、t16v [紧预解 (3)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)及各自候选前提。记 $\theta_s=\tanh s$、$h_s=\sqrt{1+\operatorname{sech}^2s}-1$、$G_s=e^{-sB}$、$V_s=e^{\theta_s P} G_s$。因 $V_s$ 值域稠密，
$$
    V_s^*m_s=M,\qquad \|m_s-u_{h_s}\|\le C h_s g(h_s)
$$
中的 $m_s$ 唯一，且 $m_0=M$。$p=|\mathbf P|$。二次配对左槽反线性。

## 结论

若真面二次向量 $F$ 满足 $\|e^{\gamma p}F\|<\infty$ 对每个 $0<\gamma<1$ 成立，则
$$
   \mathscr L_t(F)=
       \begin{cases}
          \langle M,G_{-t}F\rangle,& t\le0,\\
          \langle m_t,e^{\theta_t P}F\rangle,& t>0
       \end{cases}                                                  \tag{1}
$$
是沿整个实轴实解析的复值函数。若还对 $BF$ 满足同一假设，$F\in\operatorname{Dom} B$，则 $\partial_t\mathscr L_t(F)=\mathscr L_t(BF)$。特别对 $\mathbf1_{p\le R}F=F$、$R\ge1$，有
$$
 \boxed{\qquad
   \mathscr L_t(F)=\langle\xi(0),e^P F\rangle
                         +O_R(h_t g(h_t)\,\|F\|)\qquad (t\to\infty).
       \qquad}                                                      \tag{2}
$$
右边原点磁迹用同一有界水平动量截断即可。定义 (1) 时没有将 $e^{tB}$ 当成作用于 $F$ 的二次空间算子。

## 退回一个较晚时间

对 $0\le t\le S$ 有收缩延拓
$$
       W_{S,t}=e^{\theta_S P} G_{S-t}e^{-\theta_t P},
              \qquad V_S=W_{S,t} V_t .
$$
确实对初始 $L^2$ 向量 $Z$ 满足 $e^{\theta_t P}Z\in L^2$，用[管内微分 (3)](tube.md)在 $[t,S]$ 上取 $U_s=G_{s-t}Z$、单轴两侧截断，得到
$$
         \|e^{\theta_S P}G_{S-t}Z\|\le\|e^{\theta_t P}Z\|.
$$
截断右边用所假定的指数矩和原范数支配，左边先用 Fatou。于是 $W_{S,t}$ 在 $e^{\theta_tP}$ 的值域定义且收缩，再由稠密性延拓。代 $Z=G_tF$ 即得第二式。因为 $V_t$ 值域稠密，
$$
                m_t=W_{S,t}^*m_S .
$$
所以对于任何 $S>0$ 与实 $t<S$，有
$$
             \mathscr L_t(F)=\langle m_S,e^{\theta_S P}G_{S-t}F\rangle .
                                                                    \tag{3}
$$
$t\le0$ 时同式由 $V_S^*m_S=M$ 直接得到。由[固定虚移解析 (3)](nonzero.md)，取 $\theta_S<\gamma<1$，(3) 右侧在 $|\arg(S-t)|<\arccos\gamma$ 解析。$S$ 可任意，得全实轴延拓。若可用 $BF$，导数关系先在 $t<0$ 成立，再用解析性。

## 原点磁迹的误差

在 $p\le R$ 内，$\|\mathbf1_{p\le R}\xi(0)\|\le C_R$，按[纯光端点 (2) 后](endpoint.md)用光滑截断。进一步有
$$
     \|\mathbf1_{p\le R}(\xi(0)-u_h)\|\le C_R h g(h).
$$
只须取固定平滑频窗在盘上为一，用其逆变换 $f$ 对原始磁迹和高度 $h$ 的磁迹作配对。差的平方由 $1-e^{-hA}$ 的一次型控制，按[伸缩配对 (7)](dilation.md)使用的磁增量上盖即得。故在 (1) 右侧先将 $m_t$ 换为 $u_{h_t}$，再在有界频带上以磁迹替代，最后将 $\theta_t$ 换成一。最后的代价为 $O_R((1-\theta_t)\|F\|)$。得 (2)。

## 每个整数角频率都有无穷个带边谱点

令 $\Pi_n$ 表水平转动的整数角频率，$\Pi_-$ 表翻号奇。对每个 $n\in\mathbb Z$，
$$
   \boxed{\quad
    \{\lambda>0:\mathbf1_{\{\lambda\}}(B)\Pi_n\Pi_- M\ne0\}
                         \quad\text{无界}.
      \quad}                                                       \tag{4}
$$
在磁谱的极坐标 $(p,\varphi)$ 取 $F=\chi(p)e^{in\varphi}\xi(0)$，其中 $\chi$ 非负光滑、紧支于 $1<p<2$、不恒零。按角频率的约定可换 $n$ 的符号。则 $\langle\xi(0),e^P F\rangle>0$。因为角平均为 $e^{p\cos\varphi}$ 的第 $n$ 个 Fourier 系数，按两份 $e^{(p/2)e^{\pm i\varphi}}$ 展开后严格正，磁谱在该环有正密度。$B$ 保持角频率和翻号，且在去常数空间有正谱隙和紧预解。若 (4) 的集合有界，则 $t<0$ 时 (1) 仅为有限个 $e^{t\lambda}$ 的线性组合，解析延拓后在正半轴也如此。这样的组合在正无穷不可能有非零有限极限，与 (2) 矛盾。

这个论证没有指定最小的非消失谱点。即使所有固定角频率中都有无穷多个读数，也未给最低径向谱点上的符号。
