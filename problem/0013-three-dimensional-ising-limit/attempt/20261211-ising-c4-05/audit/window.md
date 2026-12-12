# 可积高度权、壁锚和位移空间的秩判据

**ising-05，Lacia，候选条件证明。** 采用[单份最少反支 (1)](single.md)和[正壁高度核 (1)、(4)](linear.md)的输入。以下 $X$ 是任一轴距一单位的实际磁切线，$\mathcal V_X$ 是分离正时间位移表与真空的闭空间，$P_X$ 是到它的正交投影。全部结论均不以 $X$ 有尺度律为前提。

## 单个热过的高度窗

对 $t>0$ 定义有界实算子
$$
             L_t f=\int_0^\infty f(z)[X^{+,\circ}(0,t,z)]\,dz,
             \qquad L_t:L^2(0,\infty)\longrightarrow\mathcal H_X .
$$
先取内部紧支窗，后按高度二次范数连续延拓。由反射配对，
$$
         L_t^* L_t=K_{2t},\qquad T_s L_t=L_{t+s},\qquad
               \|L_t\|\le C\sqrt t\,g_X(t).
$$
核范数由[高度稿 (4)](linear.md)之前的 Schur 上盖得到。记实向量空间
$$
  \mathcal C=\{ f\in L^1\cap L^\infty:
       f\in C([0,\infty))\cap C^1((0,\infty)),\
                                 f(z)\to0\ (z\to\infty)\}.
$$
则对任一 $t>0$，
$$
 \boxed{\quad
    f\in\mathcal C,\quad f\ne0,\quad (I-P_X)L_t f=0
          \quad\Longrightarrow\quad \mathcal V_X=\mathcal H_X .
 \quad}                                                             \tag{1}
$$
因 $P_X$ 与水平平移及热转移对易，水平积分再用热转移单射性，前件给 $M_X(\alpha f)\Omega\in\mathcal V_X$，其中 $\alpha$ 为任意实水平紧支光滑窗。

[三窗合并 (1)](charge.md)对这些权仍然成立。该稿 (4) 后的近区支配只须把 $f_1,f_2$ 换成其上确界，在 $z_3=z$ 处保留 $|f_3(z)|$。另一因子 $(1+\max_i|u_i|)^{-N+b}$ 可积，因为 $N-b>2$。远区只用三份一次范数。对每个固定水平测试，取极限前的乘积用[高度界 (1)](linear.md)的各阶矩版本在高度二次范数下逼近，故也可用单侧乘法闭性。于是仍有全部 $fQ(f^2)$，$Q$ 连续。可取一枚在 $f^2$ 值域内部的非零正则值，避开 $f(0)^2$，由一维临界值零测性。它附近有一段正则值的全部原像都在共同内部紧区上。取支在这段上的光滑 $Q$，使 $fQ(f^2)$ 为非零内部紧支 $C^1$ 权。[单份稿 (1)](single.md)立即给 (1)。

## 由同一正壁自身给出权

以 $d_s=[D(0,s)]$ 表正时间 $s$ 的位移向量。定义
$$
     G_t=L_t L_t^*,\qquad
        b_r(z)=\operatorname{Cov}_+(D(0,-r),X^+(0,0,z)).
$$
由[正锚 (B)](linear.md)及[磁点解析性 (1)](depth.md)，
$$
        L_t^* d_s=b_{t+s}\in\mathcal C,\qquad
           b_r(z)\asymp z^3g_X(z)/(r+z)^6>0 .                     \tag{2}
$$
磁点在高度内部的微分可直接与反射后的热位移向量配对。由 (1)，任取一对 $t,s>0$ 即有
$$
          (I-P_X)G_t d_s=0
                    \quad\Longleftrightarrow\quad
                      \mathcal V_X=\mathcal H_X .                  \tag{3}
$$
例如可固定 $s=t=1$，无需再选择未知高度权。$G_t$ 本身按算子范数有界，其值由内部磁点热预测的连续高度积分给出。

还有任意小开段上的秩结论。若 $\mathcal V_X\ne\mathcal H_X$，则对每个非空开区间 $I\subset(0,\infty)$，
$$
 \dim\operatorname{span}\{(I-P_X)G_t d_s:s\in I\}=\infty .          \tag{4}
$$
事实上 (1) 使残差映射在 $\mathcal C$ 上单射。由 (2) 可以在 $r>t$ 中任取长的几何级数 $r_j=r_0 B^j$，$r_0>t$，使 $b_{r_j}$ 线性无关。将第 $j$ 项乘 $r_j^3$，在 $z=r_i$ 处取值再除以 $g_X(r_i)$，对角至少为绝对正常数，非对角至多 $C B^{-3|i-j|}$。固定大 $B$ 即严格对角占优。故 $I=(0,\infty)$ 时有 (4)。若某开段的像在有限维空间内，用 $d_s=T_{s-s_0}d_{s_0}$ 于 $s>s_0$ 得强实解析性，在其正交补上作解析唯一性即矛盾。特别如果单个 $t>0$ 上 $[P_X,G_t]$ 只是有限秩，已经得到单份空间全。

## 直接由分离配对计算

写 $B$ 为实系数有限正时间位移表之和，允许真空项。为避免混淆，以下每个 $B$ 都表示这些表的零时预测。定义
$$
 \begin{aligned}
      J_X(t,s)&=\|L_t b_{t+s}\|^2,\\
      e_X(t,s)&=1-\sup_{B:\,\|B\|>0}
              \frac{|\langle B,L_t b_{t+s}\rangle|^2}
                   {\|B\|^2 J_X(t,s)} .
 \end{aligned}                                                       \tag{5}
$$
第一行只读 $b_{t+s}$ 与内部两点核 $K_{2t}$，第二行另读位移表间反射矩及每张表与**一枚**内部磁点的反射矩。分离时间使全部量无须接触约定。$e_X$ 即 (3) 左侧向量的模平方除以 $J_X$，故 $0\le e_X<1$，任一位置为零均足够。特别 $e_X(1,1)\le1-c$ 有绝对常数。只需取 $B=d_1$，此时分子为 $\|b_2\|_2^4\gtrsim1$，分母由 (2) 及核范数有统一上界。

伸缩换算为
$$
            e_{\sigma_\lambda X}(t,s)=e_X(\lambda t,\lambda s).
                                                                     \tag{6}
$$
确实 $b_{r,\sigma_\lambda X}(z)=\lambda^3 b_{\lambda r,X}(\lambda z)/g_X(\lambda)$，故 $L_{t,\sigma_\lambda X}b_{t+s,\sigma_\lambda X}$ 对应于 $L_{\lambda t,X} b_{\lambda(t+s),X}$ 乘 $\lambda^2/g_X(\lambda)^2$。两空间的投影对应，相同常数在 (5) 中消去。

## 非固定紧轨道上出现的正间隙

若给每一条实际切线与自身二倍、三倍重标的位移全阶连通核同比，并采用[参照单射 (6) 后](reference.md)与 07 [有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，则 C 失败时存在非空紧的伸缩不变极小集 $K$，其上无一固定点。这里先取某一条非固定轨道的闭包。由参照单射，包含任一固定点都会迫使原轨道固定。再在该闭包中取包含意义下极小的非空紧不变集，嵌套紧集性质给存在性。按[单份稿末节](single.md)，$K$ 上 $\mathcal V_X\ne\mathcal H_X$ 处处成立。

此时存在 $\epsilon,\eta,L>0$，使任意 $X\in K$、任意长 $L$ 的对数时间区间内，都有长 $\eta$ 的子区间，其上
$$
                     e_X(e^u,e^u)\ \ge\ \epsilon .                 \tag{7}
$$
证明先注意 $X\mapsto e_X(1,1)$ 上半连续。固定任一有限表，反射配对和范数沿切线列连续，见[短距稿 (3) 后](zoom.md)的对角传递。式 (5) 的高度积分可以先截在内部紧区，再由 (2) 的统一可积上盖和 $\|[X^{+,\circ}(0,1,z)]\|\le C$ 去截断。对每个表只在其范数为正的开集上取商即可，所以上确界下半连续。由 (3)，$K$ 上该函数处处正。紧集 $K$ 被闭集 $\{e_X(1,1)\ge1/n\}$ 的可数并覆盖。Baire 定理给某个 $n$ 和非空相对开集 $O$，在其上 $e_X(1,1)\ge1/n$。缩小为非空相对开集 $O'$，取小 $\eta>0$，使从 $O'$ 出发在 $[0,\eta]$ 内的对数伸缩均留在 $O$。每个 $X$ 的双向伸缩轨道在 $K$ 稠密，故 $O'$ 的伸缩平移覆盖 $K$，取有限子覆盖即有共同等待上界。配合 (6) 得 (7)。

同一论证可把 (7) 左端换为任一固定有限组线性无关 $f_1,\ldots,f_n\in\mathcal C$ 的
$$
               \min_{\sum_j c_j^2=1}
           \left\|(I-P_{\sigma_{e^u}X})
                    L_{1,\sigma_{e^u}X}\sum_j c_j f_j\right\|^2.
$$
由 (1) 和系数球面的紧性，它在 $K$ 处处正。上半连续只需对每个固定系数的位移表近似取下确界。此处 $\epsilon,\eta,L$ 可依所选有限组。

因此在所述自比较前提下，若能对每条实际切线证 $e_X(e^u,e^u)$ 在长对数区间上的平均有趋零子列，即够推出 C。尚未得到这个平均估计。进一步，[统一缺额稿 (6)–(8)](uniform.md)用变动片空间的极限证明了任何非固定轨道全倍率同一正下盖，这也把平均要求放宽到任意倍率列的下极限为零。
