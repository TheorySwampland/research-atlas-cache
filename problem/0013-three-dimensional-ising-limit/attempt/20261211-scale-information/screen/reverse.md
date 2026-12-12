# 格边报告的四次势与反向热方程

ising-c4-04，Lacia。沿用 [局部累积量](tree.md)、[小盒三次预测](cubic.md) 和 [比熵稿](rate.md) 的同题候选输入。原格为三维最近邻单位耦合、精确临界、零场、无限体积自由态。本页处理任意固定 $L<\infty$ 下首端在 $Q_{LR}$ 内的任意格边组 $\Lambda$，不要求读满一盒，也不要求 $L$ 小。无冻结。下页用此结果从[整份报告的对数似然](likelihood.md)中剥离原格项。

## 四次势

$X$ 暂表 $\Lambda$ 上的格边自旋差向量，$A,K$ 为其二阶、四阶累积量。写
$$
 \begin{split}
  b_R&=A_R/R^3\asymp g_R,\qquad
  \ell_R=A_R^2/R^3,\qquad S_r=r^{3/2}g_r,\qquad B_r=r^{3/2}g_r^2,\\
  Y_v&=vX+\mathcal B_v,\qquad Q_v=vI+v^2 A,\qquad L_v=A-v A^2 .
 \end{split}
$$
这里 $A_R$ 是[高斯窗标准差](../edge.md)，$g_r^2$ 是原格轴向二点，$\mathcal B$ 是独立标准布朗运动。下文在 $0\le v\le s$ 上工作，$s^3\ell_R\to u\in(0,\infty)$。用 $T[U]$ 表全收缩，保留外腿时在 $T$ 上标明。$P_{5,\Lambda}$ 用 [比熵 (1)](rate.md) 的式子，矩阵和张量全在 $\Lambda$ 上取，外部对 $i$ 的和也遍历 $\Lambda$。令
$$
 \begin{split}
   \Phi_v(y)
     &=P_{5,\Lambda}(v)+\tfrac12 L_v[:y^2:_{Q_v}]
        +\tfrac1{24}K[:y^4:_{Q_v}]-\tfrac{v^4}{24}\|K\|_{\rm HS}^2,\\
   P_i(v,y)&=\partial_i\Phi_v(y)=(L_v y)_i+\tfrac16 K_i[:y^3:_{Q_v}],\\
   \mathscr R_v
     &=(\partial_v+\tfrac12\Delta)\Phi_v+\tfrac12|\nabla\Phi_v|^2 .
 \end{split}                                                        \tag{1}
$$
Wick 多项式按 $\exp\{z\cdot y-z\cdot Q_v z/2\}$ 的各阶导数定义。特别 $E\Phi_v(Y_v)=P_{5,\Lambda}(v)$，且 $P_i$ 正是小盒稿的预测多项式。

**结论。** 对上述任意格边组一致有
$$
                 \int_0^s \|\mathscr R_v(Y_v)\|_2\,dv\to0.           \tag{2}
$$
因 $(\partial_v+\Delta/2)e^{\Phi_v}=e^{\Phi_v}\mathscr R_v$，这是指数势的相对误差。范数在实际报告律下取。没有假设 $e^{\Phi_v}$ 对高斯概率可积。

## 静态高阶矩

记 $N=R^{3/2}$、$\lambda_R=\sqrt R B_R$，于是 $S_R=N g_R$。以下各常数可依赖 $u,L$ 和固定张量阶数。反复用到
$$
 \begin{split}
   N s^3&\asymp B_R^{-1}\to0,\qquad
   s^2\lambda_R\asymp g_R^{2/3}\to0,\\
   N s^4\lambda_R&\asymp R^{-1/2}g_R^{-2/3}\to0 .
 \end{split}                                                        \tag{3}
$$
由[滑动幂](lower.md#先验输入)的 $1/2<a\le b<3/4$ 即得。

对任意 $n\ge2$，把静态累积量 $K_n$ 的槽按任意方式拆成两组非空指标，视为两个计数测度二次空间之间的矩阵。写 $\|\cdot\|_{\rm op}$ 为任一这种展平的算子范数。则
$$
 \begin{split}
    \|A\|_{\rm op}&\lesssim1,\qquad
    \|K\|_{\rm HS}\lesssim N,\qquad \|K\|_{\rm op}\lesssim\lambda_R,\\
    \|K_n\|_{\rm HS}&\lesssim_n S_R^{n/3}\qquad(n\ge6).
 \end{split}                                                        \tag{4}
$$
$A$ 的绝对行和有界，$K=K_4$ 的单行二次范数有界，见 [累积量 (1)](tree.md)。对 $K$ 的直径 $r$ 档，按左组首边归属边长 $r$ 的不交立方拆开，始终用二幂档。各片右指标只在该立方的固定倍加大内，重数一致有界。每片的 Hilbert–Schmidt 范数至多 $Cr^{3/2}B_r/r$，故展平算子在该档也有同一上盖的常数倍。逐档相加给 $\lambda_R$。

对 $n\ge6$，用 [累积量 (3)–(5)](tree.md#分组和条件投影) 的静态合并法。此法对任一预先固定的标号数成立。具体地，最小距离合并、支撑分离及归一化多项式的恒等式逐次不变，分母展开只到该标号数。静态时每组费用用相对混合的上确界界，两叶组同时保留时额外的一份比值用偶量混合，归纳不取后验矩。相同的壳计数给该稿 (4) 的递推，取 $h=0$。对任意非根组有
$$
                 U_j(r)\lesssim_j g_r S_r^{(j-3)/3}.
$$
当 $j=1,2,3$ 时原上盖分别为 $Cg_r/r,Cg_r^2,Cg_r$。用 $S_r^{2/3}\lesssim r$ 和 $g_r S_r^{1/3}\lesssim1$ 即可。当 $j\ge4$ 时，递推右边除以 $g_r$ 至多 $C_j\sum_{l\le r} S_l^{(j-3)/3}$，由滑动幂得所需上盖。故 $n$ 阶根组在 $r$ 档固定一边后的二次范数至多 $C_n r^{-3/2} S_r^{n/3}$。由于 $n(3/2-b)/3>3/2$，按倍径求和再对标记边取二次范数就得 (4)。

引入多项式 $\mathcal A_j(y)$，由 $\exp(z\cdot y)/E\exp(z\cdot Y_v)$ 在 $z=0$ 处的 $j$ 阶导数定义。对任意确定的 $j$ 阶表 $T$，
$$
      \|T[\mathcal A_j(Y_v)]\|_2\lesssim_j v^{j/2}\|T\|_{\rm HS}
                                  \qquad(j\ge1).                     \tag{5}
$$
将两个生成函数相乘取期望，展开为连接两组变量的累积量分拆。每块必须同时遇到两组。二元块展平范数至多 $C v$。偶数 $n\ge4$ 的块为 $v^n K_n$，展平范数至多 $C_n v^{n/2}$，用 (3)–(4) 及 $s^3 S_R^2\lesssim1$。其余块为零。一种分拆的展平矩阵在两侧各自排列后是这些矩阵的张量积，范数乘起来至多 $C_j v^j$。这证明 (5)。

设 $[F]_{\rm c}=F-EF$，$T$ 可先对称化。对 $1\le j\le4$，$[:Y_v^j:_{Q_v}]_{\rm c}=\mathcal A_j(Y_v)$。对 $j=5,6$ 则有
$$
     [T[:Y_v^j:_{Q_v}]]_{\rm c}
       = T[\mathcal A_j(Y_v)]
          +\binom j4 v^4 (T:K)[\mathcal A_{j-4}(Y_v)],              \tag{6}
$$
$T:K$ 表收缩四槽。这由上述两个生成函数的比直接展开，$j=6$ 时整六元块已经中心化掉。

## 热方程中的抵消

下文将 $(v,Y_v)$ 简写，$Q=Q_v,L=L_v$。写 $K:M$ 表与矩阵 $M$ 收缩两腿。求导时
$$
       (\partial_v+\tfrac12\Delta_y):y^j:_{Q_v}
          =-2v\binom j2\operatorname{Sym}\big(A\otimes :y^{j-2}:_{Q_v}\big),
$$
$\operatorname{Sym}$ 为标号平均。梯度平方的一次乘三次产生四阶表与一次配对的二阶表。后者的系数为 $K:(LQ)/2$，与上式微分出的 $-v K:A/2$ 合并，利用 $LQ=vA-v^3A^3$，只余 $-v^3 K:A^3/2$。完全展开为
$$
 \begin{split}
 [\mathscr R_v]_{\rm c}
  =\Big[&
   \tfrac12(-2v A^3+v^2 A^4-v^3 K:A^3)[:Y_v^2:_Q]\\
   &+\tfrac16\sum_{i,j,k,l,m}L_{ij} K_{iklm}(:Y_v^4:_Q)_{jklm}\\
   &+\tfrac1{72}\sum_i (K_i[:Y_v^3:_Q])^2\Big]_{\rm c}.
 \end{split}                                                        \tag{7}
$$
这里 $K:A^3$ 用 $A^3$ 作为一枚矩阵。第一行 $A^3,A^4$ 的 Hilbert–Schmidt 范数为 $O(N)$，$K:A^3$ 为 $O(N\lambda_R)$，第二行四阶表为 $O(N)$。用 (5) 得这两行的二次范数至多 $C N(v^2+v^4\lambda_R)$。

第三行的两份三次 Wick 多项式按 $j=0,1,2,3$ 次跨配对展开，$j=3$ 为常数。提取 $v^j$ 后，余下的 $6-2j$ 阶 Wick 多项式系数是两份 $K$ 之间收缩一条单位腿和 $j$ 条 $Q/v$ 腿。其 Hilbert–Schmidt 范数至多 $C N\lambda_R$，因为两侧各至少留一腿，用一份 $K$ 的展平范数和另一份的 Hilbert–Schmidt 范数即可。故 (5) 合计花 $C N v^3\lambda_R$。

$j=0$ 时 (6) 还需对这份六阶表收缩另一份 $K$。所得二阶表的 Hilbert–Schmidt 范数至多 $C N\lambda_R^2$。确实，第三份 $K$ 的四腿在原两份间分成 $p,4-p$，$1\le p\le3$。选仍有自由腿的原表放在最后。其余两表之间先收缩一至三腿，范数至多 $C N\lambda_R$，再与最后一表收缩一至三腿，至多多花 $C\lambda_R$。这里若第二次收缩前中间表还有自由腿用其 Hilbert–Schmidt 范数，若已无待留的自由腿则用它作为输入向量。由 (6) 此项花 $C N v^5\lambda_R^2$。综上，
$$
       \int_0^s\|[\mathscr R_v]_{\rm c}\|_2\,dv
          \lesssim N(s^3+s^4\lambda_R+s^6\lambda_R^2)\to0           \tag{8}
$$
由 (3)，其中 $s^6\lambda_R^2=(s^4\lambda_R)(s^2\lambda_R)$。

## 确定项

沿实际 $Y_v$ 作 Itô 微分，用 (1) 的期望给
$$
  E\mathscr R_v(Y_v)
     =P_{5,\Lambda}'(v)
        -\tfrac12\sum_{i\in\Lambda}\big(2E X_i P_i-E P_i^2\big).
$$
按 [比熵 (4)–(5)](rate.md#局部预测多项式的确定项) 的有限组代数展开，每一边括号内与该稿 (1) 有限组 $Q_i(v)$ 的差至多
$$
                C\big(v^5+v^5 E_{CR}^2+v^6 B_{CR}^2\big),
$$
其中 $C$ 可依赖 $L$，$E_{CR}=o(B_R)$ 用 [小盒 (3)](cubic.md#张量收缩)。这里仅用该式对静态信号的控制，无精度限制。积分再乘 $O(R^3)$ 趋零，用 $R^3s^6\asymp B_R^{-2}$ 和 $B_R\to\infty$。这与 (8) 合并即得 (2)。

## 在四次势下看三次统计量

本节给下页用到的有界域配套估计。设 $f$ 为固定光滑紧支窗，$c$ 为 [三阶统计量 (2)](../edge.md) 的有穷表。要求 $\Lambda$ 覆盖窗内及其固定格边邻带上的观测。把平移后乘 $f(x/R)$ 的三槽系数在所有 $x$ 上相加，再按三腿对称化，所得实表记为 $C_R=C_R(f,c)$。写
$$
    H_v(f,c)=\tfrac{b_R}6 C_R[:Y_v^3:_{Q_v}],\qquad p_v=\nabla_y H_v .
$$
微分算子作用在代入 $Y_v$ 之前。对每个固定的 $(f,c)$ 有
$$
 \begin{split}
    &\int_0^s \|(\partial_v+\tfrac12\Delta_y+P\cdot\nabla_y)H_v\|_2\,dv\to0,\\
    &\int_0^s p_v(f,c)\cdot p_v(f',c')\,dv
      \ \xrightarrow{L^1}\ \frac{u}{6}\langle S c,S c'\rangle\int f f',
 \end{split}                                                        \tag{9}
$$
其中 $S$ 是格边表上重排和重新锚定的平均投影。与 $S_r$ 区别，下标 $r$ 总表示尺度。

证第一式。$C_R$ 的展平算子范数为 $O(1)$，Hilbert–Schmidt 范数为 $O(N)$，因为单行支撑有界，条目一致有界。暂略 $b_R$。热微分项为 $O(v)$ 乘 $C_R:A$ 与 $Y_v$ 的线性收缩，表的二次范数 $O(N)$。$P$ 的线性部分乘 $p_v$ 产生三阶与一阶 Wick 表，系数的 Hilbert–Schmidt 范数分别 $O(N),O(vN)$，后一式因 $C_R$ 的三槽都在固定距离内。两部分合计的随机二次范数至多 $C N v^{3/2}$。

$P$ 的三次部分乘 $p_v$，在 $j=0,1,2$ 次跨配对并提取 $v^j$ 后，系数由 $C_R,K$ 收缩一条单位腿与 $j$ 条 $Q/v$ 腿得到，余下 $5-2j$ 腿。$j=0,1$ 时分别用 $C_R$ 的展平界和 $K$ 的 Hilbert–Schmidt 界，费用 $O(N)$。$j=2$ 时三阶表整份收缩，改用 $K$ 的展平界，费用 $O(N\lambda_R)$。$j=0$ 的 (6) 另有一次内部四腿收缩，付 $O(N\lambda_R^2)$ 即够。具体地，外接的四阶表若从 $C_R$ 取一腿，先将两份 $K$ 收缩三腿，再由 $C_R$ 收缩两腿。若从 $C_R$ 取两腿，先将 $C_R$ 与外接表收缩两腿，再由原 $K$ 收缩三腿。故恢复 $b_R$ 后，(9) 首行左端至多
$$
             C b_R N(s^{5/2}+s^{7/2}\lambda_R+s^{11/2}\lambda_R^2)
                     \ \longrightarrow\ 0 ,
$$
因为 $b_R N s^{3/2}\asymp1$ 且 $s^2\lambda_R\to0$。

证第二式。每个 $p_v$ 坐标只读固定邻域。用 $\mathcal B_v$ 与 $vI$ 代替 $Y_v$ 与 $Q_v$ 后，逐坐标误差的二次范数至多 $C b_R v^{3/2}$，原二次范数至多 $C b_R v$，用 $X$ 有界即可。积分并对站求和，代价 $O(R^3 b_R^2 s^{7/2})=o(1)$。替换后的乘积在每个固定时间具有有限依赖，中心化和的二次范数至多 $C N b_R^2 v^2$，积分趋零。未中心化均值的积分为
$$
              \tfrac{b_R^2 s^3}{6}
                    \langle C_R(f,c),C_R(f',c')\rangle_{\rm HS}.
$$
后面的内积除以 $R^3$ 趋于 $\langle S c,S c'\rangle\int f f'$，由固定支撑的重新锚定只移动窗有界格距和 Riemann 和可得。这证明 (9)。
