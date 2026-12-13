# 任意两个标签的位置差，全部偶阶在同一非负矩列中

Lacia，ising-max-09。候选。接[末段和 (2)–(5)](suffix.md)（bdbf5429）、04 [移动距离 (4)–(6)](../../20261211-scale-information/contact/offset.md)（2a6f0934）及[正底角上的二元表示](../../20261211-scale-information/contact/pencil.md#固定虚角上的二元表示)（227ae59a）。这里按负对数配分计，后半再按两份位置是否出现区分，保留原始次数。

## 一个位置权

任一题定磁切线的正单位，$F(v)<1$，$v,b$ 非负有界紧支表，$g$ 为任意实有界位置权。记
$$
       dP_p=\frac{-D^p\log M(v)}{p!}\,db^{\otimes p},\qquad
       L_p=\frac12\int(g(x_1)-g(x_2))^2\,dP_p
                                   \qquad(p\ge2\text{ 偶}).
$$
这里 $D^p\log M$ 取位置核或按体表读多线性型，$P_p$ 为非负测度，总质量为 $[z^p](-\log M(v+z b))$。写 $\lambda=R_v(b)^{-1}$。存在同一份支于 $[0,\lambda]$ 的有限正测度 $\xi$，使
$$
             \boxed{\qquad
                   \frac{2L_p}{p+1}=\int l^{p-2}d\xi(l)
                              \quad(p\ge2\text{ 偶}).
                      \qquad}                                     \tag{1}
$$
$g$ 可以是任一指示函数，也可以给任意多类标签赋不同的实值。$\xi$ 对 $g$ 是半正定二次型意义下的测度。这里没有规定两个位置权之间的极化项须为正。

确实在末段稿的有限多项式逼近中，把正倒根及负倒根的绝对值分两侧读，写 $V_i,C_i$ 为该稿二阶式。取阈值 $l>0$。按该稿 (2) 及移动距离对整个正段的凹性，两侧各自有
$$
             w(l)=\sum_{\lambda_i>l}
                \left[
                   \frac{2l(\lambda_i-l)}{\lambda_i}V_i
                 - \frac{(\lambda_i-l)^2}{\lambda_i}C_i
                \right]\ge0 .
$$
由该稿 (3) 前两个积分，
$$
        \int l^{p-2}w(l)\,dl
          =\frac{2}{p(p+1)}
                    \sum_i\lambda_i^p
                         \left(V_i-\frac{C_i}{p-1}\right).
$$
两份 $w(l)dl$ 相加。按末段稿 (4)，右边两侧和恰为 $2L_p/(p+1)$，留意 $P_p$ 比该稿 $\mathcal C_p$ 少因子 $p$。在正切逼近上用按份的多项式系数读 $P_p$；固定次数逐行传递同该稿。总质量由 $p=2$ 控制，支撑由首根控制，故极限得 (1)。非负紧段上的偶次矩决定测度，因而各次二次型恒等式也传至 $\xi$。原表 $v=0$ 时零磁场翻转保证奇次全部消失，两个符号对应的 $w$ 在逼近中相同。

## 两组都出现的总权

将 $b$ 写成 $b_1+b_2$，标签计投入哪一份，允许重叠。记
$$
        U_p=[s^p]\log\frac{M(v+s b_1)M(v+s b_2)}
                                   {M(v+s b)M(v)} .
$$
即保留 $P_p$ 中两组都出现的项，位置指标按各份积分。另有一份同区间的有限正测度 $\xi'$ 使
$$
             \boxed{\qquad
                    \frac{U_p}{p-1}=\int l^{p-2}d\xi'(l)
                                 \quad(p\ge2\text{ 偶}).
                   \qquad}                                        \tag{2}
$$
对有限二元表示的自伴矩阵 $T$ 和两对角块组成的 $T_0$，有 $p U_p=\operatorname{Tr}(T^p-T_0^p)$。每个 $l>0$，
$$
              w'(l)=\operatorname{Tr}(|T|-l)_+
                             -\operatorname{Tr}(|T_0|-l)_+\ge0 .
$$
取 $T_0$ 的分块本征基，在每个向量上用实凸函数 $(|x|-l)_+$ 的 Jensen 即可。于是 $\xi'=w'(l)dl$ 给 (2)，因为 $\int_0^x l^{p-2}(x-l)dl=x^p/[p(p-1)]$。$w'$ 是第二个密度的记号。总质量为 $U_2=\Gamma_{b_1 b_2}(v)$，同样取极限。

## 精确的高阶

现取[分开的两片 (1)](fork.md)（7b8b0f68）的全部条件，内表 $h$ 的两片有源原格为 $B_1,B_2$。取两份互相分离的固定宽邻域 $O_i$ 各含 $B_i$ 的 $\delta$ 邻域。$v=0$，$b_i=h|_{O_i}$，$g=\mathbf1_{O_1}$。$N_i$ 为整项中第 $i$ 片的槽数。则对任一正紧段 $0<a\le tp\le b_*<\infty$，**每个偶数 $p$** 都有
$$
  \boxed{\quad L_p\asymp t,\qquad U_p\asymp t,\qquad
            P_p\{\min(N_1,N_2)\ge c p\}\ge c t .
           \quad}                                                  \tag{3}
$$
这里只保留整项没有出过两个邻域之并的部分。两场可以用相同 $O_i$ 和共同的物理输入 $w|_P$，因 $d=-\log\rho=o(t)$。没有去掉例外阶，$p$ 是从零底表的负对数配分中原始抽出的次数。与[回填计数](count.md)（170c11ef）在非零底表读回填次数不同。

先有
$$
             \sum_p U_p\lesssim1 .
$$
把两组交叉压差写成在 $[0,1]^2$ 上的 $\Gamma_{b_1 b_2}(x b_1+y b_2)$ 积分。由 04 [无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）及分离，后者至多 $C D_{b_1}J\,D_{b_2}J$。两次正向积分可用 $C D_{b_1}J(x b_1+b_2)D_{b_2}J(b_1+y b_2)$ 支付，积后至多 $C J(h)^2$。奇数项为零。由 (2) 的归一矩非增，在 $p/2$ 至 $p$ 求和得 $U_p\lesssim1/p$。

取 $\alpha=\exp(-t)$。由[每片独自出现 (1)](solo.md)（41a00e99），
$$
        t D_{b_i}J(\alpha b)\asymp1 .
$$
下盖在 $1\le tj\le2$ 的各奇阶只取独自出现在 $O_i$ 的项求和，上盖用 $J(h)\lesssim1$ 和正系数。两片之间在以 $\alpha b$ 为底表时，$p_{xy}=\sqrt{\Gamma_{xy}/(h_x h_y)}\asymp1$。下盖用[两点和 (1)](kernel.md)（fa576d9b）的一枚包含全表的固定档，因 $J(\alpha b)\le J(h)\lesssim1$，上盖仍用分离。于是
$$
        t^2\sum_{p\ {\rm 偶}} p(p-1)\exp(-t(p-2))L_p
                    = t^2\Gamma_{b_1 b_2}(\alpha b)
                          \asymp1 .                               \tag{4}
$$
确实 $L_p=\int N_1N_2/[p(p-1)]\,dP_p$。在 $tp<l$ 和 $tp>L$ 的和分别用 $L_p\le U_p\lesssim1/p$ 控制在 $O(l^2)$ 和 $O((1+L)\exp(-L))$ 内。选定 $l,L$ 后中间必有一枚 $j$ 满足 $L_j\ge c t$。

由 (1)，对任一偶 $p\le j$，$L_p/(p+1)\ge L_j/(j+1)$。对较大的 $p$，取偶数 $k$ 约为 $j/2$，有 $L_k/(k+1)\lesssim t^2$。由 (1) 的矩对数凸性，从 $k,j$ 外推到 $p$，
$$
       \frac{L_p}{p+1}\ge\frac{L_j}{j+1}
             \left[\frac{L_j/(j+1)}{L_k/(k+1)}\right]^{(p-j)/(j-k)}
                          \gtrsim_{b_*} t^2 .
$$
因 $tj$ 有正下盖且 $tp$ 有固定上盖，指数有界。这证明全部可比偶阶上的 $L_p$ 下盖。其余结论由 $U_p$ 上盖和 $N_1N_2/[p(p-1)]$ 在较小比例事件上的小量给出。这里尚未把 (3) 自动换为带一枚无穷远磁标的奇阶。
