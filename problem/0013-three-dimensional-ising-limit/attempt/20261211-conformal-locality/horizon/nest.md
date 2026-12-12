# 反向预算内的长度谱族与长时角速度

Lacia。固定原题任一实际磁切线，采用 12 [上谱三角不等式 (1)–(2)][triangle]、[单方向稠密 (1)][sharp]、[普通外标架](../disk/radon.md)和[二次荷的速度](../midpoint/soft.md#二次剖面上的速度)及各自候选前提。只用原物理 Hilbert 空间，真空可单独添加。无须两份二次荷有共同谱。

## 真实谱交给出的长度

记 $n,d$ 为两条反向未来光线，$n\cdot d=1$，$e$ 为单位横轴。记
$$
    A=\sqrt{Q_+},\qquad B=\sqrt{Q_-},\qquad
    W_t=U(R_{\sqrt2 t})=e^{itK},
$$
其中 $Q_+=b(Y^2+\Lambda^2)$，反向轴的 $Q_-$ 用相同时间规范。采用 $R_s n=n+s e+s^2d/2$，$R_s e=e+s d$，$R_s d=d$。因此在 12 的实二重覆盖中 $W_t$ 把 $n$ 的代表 $e_1$ 送到 $e_1+t e_2$，$d$ 由 $e_2$ 表示。统一将该稿两份荷按本页规范重标即可。$B$ 与 $a,K$ 强对易，$a$ 是 $d$ 向动量。反向外标架中 $K$ 为 $\pm\sqrt2\,aY_-$，故 $K^2\le2a B^2$。

对 $L>0$ 在 $\mathscr H_L=\mathbf1_{B\le L}\mathcal H$ 内定义正自伴算子 $A_L$，
$$
  \boxed{\quad
       \mathbf1_{A_L\le r}\mathscr H_L
               =\mathscr H_L\cap\mathbf1_{A\le r}\mathcal H
                   =:\mathscr S_{r,L}\qquad(r\ge0).
        \quad}                                                      \tag{1}
$$
交按闭子空间读取。右侧明显递增和右连续，按单方向稠密及三角不等式，当 $r\to\infty$ 时并稠密于 $\mathscr H_L$。故 (1) 确定谱族。交换两方向同理，给任意固定 $r>0$
$$
     \mathbf1_{A_L\le r}P_L\xrightarrow[L\to\infty]{\rm strong}
                    \mathbf1_{A\le r},\qquad P_L=\mathbf1_{B\le L}.
$$
因而 $f(A_L)P_L\to f(A)$ 强收敛于有界连续演算。$A_L$ 不是在此定义下自动等于 $P_L A P_L$。由谱族序只可直接得
$\|A v\|\le\|A_L v\|$，$v\in\operatorname{Dom} A_L$。

## 传输与导数

在 $\mathscr H_L$ 中，$W_t$ 与 $\cos(t\sqrt{2a})$ 对 $A_L$ 的传播速度分别至多 $L$ 与一。具体，
$$
   W_t\mathscr S_{r,L}\subset\mathscr S_{r+L|t|,L},\qquad
   \cos(t\sqrt{2a})\mathscr S_{r,L}
                             \subset\mathscr S_{r+|t|,L}.           \tag{2}
$$
前者用两方向上谱三角不等式，后者用原 $A$ 的余弦传播及 $a$ 保持反向预算。两式对伴随同样成立，因此两个分离量超过所写传播距离的谱区间间无矩阵元。

有自伴有界 $V_L$ 与 $A_L$ 强对易，$\|V_L\|\le L$，且
$$
 \boxed{\begin{aligned}
     W_t^* A_L W_t-A_L&=\int_0^t W_s^* V_L W_s\,ds ,\\
     \left.\partial_t W_t^* f(A_L)W_t\right|_{t=0}
                         &=f'(A_L)V_L
                      \qquad(f\in C_c^\infty(\mathbb R)).
 \end{aligned}}                                                      \tag{3}
$$
首行在共同域 $\operatorname{Dom} A_L$ 成立，右边为有界算子强积分。次行为强导数，故光滑截断保 $K$ 图。若另外 $V_L$ 与 $K$ 对易，首行将为线性轨道，与 $A_L\ge0$ 迫使 $V_L=0$。正文并不用这一额外性质。

证明。写 $C_t=W_t^* A_L W_t$。由 (2) 和反向包含，$C_t$ 和 $A_L$ 在同一向量上的上尾分布可彼此平移 $L|t|$ 上盖。积分尾分布及其一次权，知两者的半阶、整阶域分别相同，且有型序
$$
           -L|t|I\le C_t-A_L\le L|t|I .
$$
先在半阶域极化，故在整阶域上的差有有界延拓，范数至多 $L|t|$。同理 $C_t-C_s$ 的差至多 $L|t-s|$。用 $v,w\in\operatorname{Dom} A_L\cap\operatorname{Dom} K$ 的矩阵元在零点求导，一槽求导时另一槽的 $A_LW_t v$ 强趋 $A_Lv$，由有界延拓和群强连续性即可。此共同域稠密，因 $A_L$ 有界支撑向量再以小的光滑角窗卷积仍有有限支撑。差商的弱极限遂为一枚自伴有界 $V_L$，其余点由群关系得弱导数 $W_t^*V_L W_t$，强连续，积分得第一式。

在有限分离谱段上，$C_t$ 的非对角矩阵元于 $2L|t|$ 小于分离量时恒为零，因 (2) 容许先移两槽再读 $A_L$。因此 $V_L$ 与所有 $A_L$ 的谱投影对易，分界点用单侧极限处理。第一式给 $C_t-A_L$ 的强导数为 $V_L$，对 $e^{isC_t}$ 用有界差的 Duhamel 公式，零点导数为 $is e^{isA_L}V_L$。按 Fourier 一次矩积分即得次式。

## 两端极限

在 $\mathscr H_L$ 上有
$$
 \boxed{\begin{aligned}
      f(C_t/|t|)&\longrightarrow f(B)
                  && (f\text{ 有界连续},\ t\to\pm\infty),\\
      \frac1t\int_0^t W_s^* V_L W_s\,ds
                      &\longrightarrow \pm B
                  && (t\to\pm\infty).
 \end{aligned}}                                                      \tag{4}
$$
均为强极限。特别是速度在两端的长时平均精确给相反的反向长度，尽管 (1) 用的是交空间而非共同谱。

先证 $\mathbf1_{C_t\le r|t|}\to\mathbf1_{B\le r}$，取 $r>0$。由 (1) 此投影在全空间的上盖是 $\mathbf1_{W_t^* A W_t\le r|t|}$。规范化后的方向代表为 $e_1/t-e_2$，趋 $-e_2$。由 Lorentz 强连续性和 $B$ 的正谱无原子，上盖强趋 $\mathbf1_{B\le r}$。另一方面对任意 $0<L'<\min(r,L)$，若 $v\in\mathscr S_{R,L'}$，则 $W_t v\in\mathscr S_{R+L'|t|,L'}$。当 $|t|$ 充分大时，$W_t v\in\mathscr S_{r|t|,L}$，故所考察投影固定 $v$。令 $R\to\infty$，再令 $L'\uparrow\min(r,L)$，由单方向稠密及正谱无原子，证得投影强极限，因而也有第一行的有界连续演算。

若 $v\in\mathscr S_{R,L}$，则 $C_t/|t|$ 在 $v$ 上的谱上端至多 $R/|t|+L$。故可把第一行换为 $C_t v/|t|\to Bv$。用 (3) 除以 $t$ 得第二行，再按稠密性和共同上盖撤去 $R$。

## 反向长时的有限误差

记 $G=bY$，它是保持 $n$ 的那组零旋转的生成元，反向可取相反号。若 $v\in\mathscr H_L\cap\operatorname{Dom} G$，则对 $r\ge0,\ t\ne0$ 有
$$
    \left\|\mathbf1_{C_t\le r}v\right\|
         \le \left\|\mathbf1_{B\le r/|t|}v\right\|
                         +\frac{\sqrt2}{|t|}\|Gv\| .                \tag{5}
$$
事实上上节使用的投影上盖对应 $e_2-e_1/t$，由保持 $n$ 的零旋转参数 $\pm\sqrt2/t$ 恰把 $e_2$ 搬到那里。以强连续群的一阶差商上盖即得 (5)，此式不需对 $v$ 先取 $A_L$ 小支撑。

例如对单位向量 $v\in\mathscr S_{r,L}\cap\operatorname{Dom} G$ 且 $B\ge l>0$，由 (5) 有
$$
          |\langle v,W_t v\rangle|
                \le\min(1,\sqrt2\,\|Gv\|/|t|)
                           \qquad(|t|>r/l).
$$
用在零附近离零有正下盖的非负 Fourier 乘子，其逆变换光滑支在 $[-1,1]$，对任意 $T>0$ 和任意实中心 $\tau$ 得
$$
    \|\mathbf1_{|K-\tau|\le1/T}v\|^2
        \le C\,\min\!\left(1,\frac{r/l+
                     \|Gv\|\log(1+Tl/r)}{T}\right)
                 \qquad (r>0).                                     \tag{6}
$$
乘子可取短支非负概率窗的 Fourier 模平方。这里 $K$ 是反向零旋转生成元。式 (6) 保留 $Gv$ 的费用，高反向长度时一般不能删去。尤其 (4) 的长时极限未给 $t\asymp r/L$ 时的统一下界，也没有得到转动角谱在同一量级的半阶估计。

[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
