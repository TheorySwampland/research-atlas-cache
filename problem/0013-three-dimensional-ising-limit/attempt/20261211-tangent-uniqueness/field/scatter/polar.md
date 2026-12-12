# 两块酉矩阵的极分解与迹长度

取[酉块稿 (1)–(3)][scatter]与[二维坐标稿 (2)–(4)][chart]的两块酉矩阵 $U$，$U-I$ 为 Hilbert–Schmidt，$\|U_{12}\|_2\le t<1/2$。以下下标 $1,2$ 用在范数时分别为迹范数、Hilbert–Schmidt 范数。本页是算子引理，用于对根的**条数**作[全谱变差估计][count]。不需假设角间距或独立谱的重数。

## 极分解

存在酉矩阵 $V_1,V_2$ 及二块到一块的算子 $B$，使
$$
      U=\begin{pmatrix}
            A&B\\-B^*&D
         \end{pmatrix}
          \begin{pmatrix} V_1&0\\0&V_2\end{pmatrix},
    \quad A=(I-BB^*)^{1/2},\quad D=(I-B^*B)^{1/2},\quad
                 C=B(I+D)^{-1}.                                    \tag{1}
$$
事实上 $U_{11}U_{11}^*=I-U_{12}U_{12}^*$ 可逆，且 $U_{11}$ 为恒等加紧算子，所以 $U_{11}$ 可逆。它的左右模平方酉等价，故 $\|U_{21}\|_2=\|U_{12}\|_2$。第二块也可逆，写 $U_{11}=A V_1,\ U_{22}=D V_2,\ B=U_{12}V_2^*$。右乘两枚酉的伴随后，第一列与第二列正交，$A B=B D$，即给 (1)。并且
$$
       \|C\|_2\le t,\qquad
       \|U_{jj}-V_j\|_1\le t^2\quad(j=1,2).
$$

固定 $z$ 在单位圆，先避开 $\operatorname{spec} V_2$。消去第二块，令
$$
       S(z)=U_{11}+U_{12}(z-U_{22})^{-1}U_{21},\qquad W=S(z)V_1^* .
$$
$z-U_{22}$ 可逆，因为 $z\ne1$ 时如有核向量，酉性使它也成为 $V_2$ 的同一特征向量。若 $z=1$ 而不在 $V_2$ 谱中，$z-U_{22}$ 仍是可逆算子的紧扰动，同理。则
$$
    \boxed{\quad
       W=(I-H)(I+H)^{-1},\qquad H=C(z+V_2)(z-V_2)^{-1}C^* .
      \quad}                                                         \tag{2}
$$
$H$ 反自伴，故 $W$ 酉。为核实次序，置 $T=zV_2^*$，则 $W=A-B(T-D)^{-1}B^*$。由 $C^*B=I-D$，
$$
    C^*(I+W)=B^*-(I-D)(T-D)^{-1}B^*
                    =(T-I)(T-D)^{-1}B^* .
$$
左乘 $C(T+I)(T-I)^{-1}$ 后得 $I-W$，这就证明了 (2)。跳过的角在下文固定闭圆弧内只有有限个。

## 角上的截断

取不碰一的闭角段 $I$ 和稍大且仍不碰一的闭角段 $I_+$，前者包含于后者的内部。以 $z=e^{i\theta}$ 读 $S$，或同时反转角的方向。令 $n\ge1$ 上盖 $V_2$ 在 $I_+$ 内的谱数，计重数。任取 $b>0$。可在 $I$ 上取一组洞 $J$ 和一条酉路径 $\widehat S$，使
$$
 \boxed{\begin{aligned}
        |J|&\le C_0 b t\sqrt n,\qquad
                         \widehat S=S\quad\text{在 }I\setminus J,\\
       \sup_{\theta\in I}\|\widehat S(\theta)-V_1\|_1+
           \operatorname{Var}_1(\widehat S;I)
                  &\le C_0(t^2+b^{-1}t\sqrt n).
 \end{aligned}}                                                     \tag{3}
$$
$C_0$ 只依角段。等式一律略去上述有限个角。与[路径引理 (3)][variation]相比，此处路径长度用迹范数，角洞围绕极分解的谱，宽度可自由调节。

确实 $V_2$ 的特征角 $\theta_j$ 在 (2) 中对应
$$
         -i\cot\!\left((\theta-\theta_j)/2\right) C P_j C^* ,
                  \qquad a_j=\|C P_j\|_2 .
$$
$P_j$ 为相应正交投影。段外谱 $I_+^c$ 贡献的上确界和一阶导数的迹范数均至多 $C_0 t^2$。段内各项用宽度 $b a_j$ 在极点两侧开洞，零项略去。对足够小的宽度，以线性插值替换洞内的余切，取圆周坐标。若宽度超过固定小常数，可把这个整项在 $I$ 上去掉，同时将该洞改为整个 $I$，只花固定倍长度。每一替换项在 $I$ 上的上确界和全变差的迹范数至多 $C_0 a_j/b$，由 $\|C P_j C^*\|_1=a_j^2$ 与余切的单调性即得。将替换后的和记作 $\widehat H$，仍反自伴。对任意两枚反自伴算子 $K,L$，只须用
$$
       \|(I+K)^{-1}-(I+L)^{-1}\|_1\le\|K-L\|_1
$$
及 $(I-K)(I+K)^{-1}=2(I+K)^{-1}-I$，由 $\sum a_j\le t\sqrt n$ 得 (3)。

另取不碰一的闭角段 $I'$，用于读取第一块的谱。若
$$
         \|V_1-I_{\rm op}\|_2^2\le C_1 n ,
$$
其中 $I_{\rm op}$ 是恒等算子，则 $S,\widehat S$ 在 $I'$ 上的谱数均至多 $C' n$。事实上 $(I-H)(I+H)^{-1}-I$ 的 Hilbert–Schmidt 范数平方至多 $4n+C t^4$ 的固定倍。先去掉至多 $n$ 秩的段内部分，余下算子的迹范数至多 $C t^2$。加回该部分只在 Cayley 变换后产生秩至多 $n$、范数至多二的差，同样适用于 $\widehat H$。与 $V_1$ 相乘并在离一开距的角段上计数即成。

## 任意比值测试的迹

设 $F(\theta,w)$ 支在 $I\times I'$ 内部，$|F|\le1$，取实光滑值。第二坐标按 $e^{iw}$ 作圆周函数。假设原函数
$$
           P(\theta,w)=\int_{\inf I}^{\theta} F(s,w)\,ds
$$
关于 $w$ 的 Lipschitz 常数不超过 $C_2$。对 $V_1,V_2$ 及 $n$ 取上节条件，另取酉矩阵 $V_0$，$V_0-I_{\rm op}$ 为紧算子。则
$$
    \boxed{\quad
       \left|\int_I \operatorname{Tr}
               [F(\theta,S(\theta))-F(\theta,V_0)]\,d\theta\right|
              \le C\big(t n+\|V_1-V_0\|_1\big).
      \quad}                                                         \tag{4}
$$
常数还可依赖两段的几何及 $C_1,C_2$。这里取 $b=1/\sqrt n$。去掉洞内对 $\widehat S$ 的替换误差成本为 $O(t n)$，按 $S,\widehat S$ 的谱数界。

对任意两枚酉矩阵 $L_1,L_2$，差为迹类且各为恒等加紧算子时，有
$$
      |\operatorname{Tr}[P(\theta,L_1)-P(\theta,L_2)]|
                     \le (\pi/2)C_2\|L_1-L_2\|_1 .
$$
写 $L_2=L_1 e^{iK}$，选 $K$ 自伴，谱在 $[-\pi,\pi]$ 中，$\|K\|_1\le(\pi/2)\|L_1-L_2\|_1$。沿 $L_1 e^{isK}$ 将 $P$ 展成圆周 Fourier 级数求导，用迹的循环性，导数的迹为 $\operatorname{Tr}[\partial_w P(\theta,L_1 e^{isK})K]$。光滑性足以逐项操作，$\partial_w P$ 的上界给结论。所用函数在一附近恒零，故两个端点的迹分别有意义。

将 $\widehat S$ 先取分段常数，在每段上积分为上式的原函数，内部端点望远镜相消后用 $\operatorname{Var}_1$，最末端点用到 $V_0$ 的迹距离。用 (3) 后即得 (4)，对每张给定光滑表取极限时再以同一迹估计作用在 $F$ 本身上即可。最后一步不需要对所有测试统一的导数上界。[路径稿 (5)][variation]所用的任意比值测试均满足这里的原函数条件。

[scatter]: ../sector/scatter.md
[chart]: chart.md
[count]: count.md
[variation]: variation.md

## 未截断的迹距离

沿用 (1)–(3) 的记号，还有
$$
   \boxed{\qquad
      \int_I\|S(e^{i\theta})-V_1\|_1\,d\theta
             \le C t^2\log(e n/t^2).
      \qquad}                                                       \tag{5}
$$
当 $t=0$ 时右侧取零。先只保留 $I_+$ 外的谱，按 (3) 的论证费用至多 $C t^2$。依次加回段内每个特征角，用秩 $r_j=\operatorname{rank}P_j$ 及迹范数的两个上盖，所增加的迹距离至多
$$
         C\min\{r_j,a_j^2/|\theta-\theta_j|\}.
$$
第一个上盖用 Cayley 变换在秩 $r_j$ 改动下的差仍为秩至多 $r_j$ 的两酉之差，第二个用 (3) 证明中的预解式恒等式。角积分给 $C a_j^2\log(e r_j/a_j^2)$。最后 $\sum r_j\le n,\ \sum a_j^2\le t^2$，按 $a_j^2$ 加权对数凹性即可。此式用于[两枚特征函数的符号](sign.md)。
