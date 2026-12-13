# 三枚远磁窗的精确 Fermat 指数

取[双粒子以下的离散谱 (1)](discrete.md)、[三点下盖 (1)](three.md)的候选前提。特别要求同一原磁切线欧氏不变，真实磁场 $s>0$，温度在[有场孤立极点域](magpole.md)。不假定 D 或 E。$A_i(x)=Y(f_i(\cdot-x))$，$f_i$ 是给定的紧支光滑测试。写
$$
      U_f(x_1,x_2,x_3)=-\langle A_1(x_1);A_2(x_2);A_3(x_3)\rangle .
$$
对任意非负非零 $f_i$，
$$
   \boxed{\qquad
       \lim_{L\to\infty} -\frac1L
                      \log U_f(Lx_1,Lx_2,Lx_3)
              =m\,\min_z\sum_i|x_i-z| .
                  \qquad}
 \tag{1}
$$
这里 $m$ 是该实际有场态的截断磁质量。对应 [Avdoshkin、Astrakhantsev、Dymarsky、Smolkin 对三点衰减的讨论](https://arxiv.org/abs/1811.03633)。此处上下两向的推导使用了实际模型的短距首项、非负场和低能谱信息，未作一般量子场论的断言。

## 将每一腿的低质量全部去掉

取 $\sqrt3\,m<m_*<2m$。$m=\mu_1<\ldots<\mu_k<m_*$ 为单磁谱严格低于 $m_*$ 的全部质量。按[低质量离散性](discrete.md)只需有限枚。置
$$
       D=\prod_{j=1}^k(\mu_j^2-\Delta),\qquad
       W_f=U_{Df_1,Df_2,Df_3},\qquad
       d=\max_{i,j}|x_i-x_j| .
$$
则任意有号测试及对平移变量的任意固定阶偏导数都有
$$
                    |W_f(x_1,x_2,x_3)|\le C_f e^{-m_* d}.
 \tag{2}
$$
常数可由固定支撑上的有限个测试半范数上盖。

取最长边为时间轴，按时间排序三枚窗，时间极值相差 $d$。去掉真空后的外端单磁窗 $D f$ 在 OS 空间中的平移范数至多 $C_f e^{-m_* t}$。这是因为对各低质量，正间隙 Yukawa 核被相应因子消去。[磁二点质量式](magpole.md#os-空间与质量壳)的其余谱均有给定下界。中间窗与前、后各隔一个固定时间切面时，其居中插入在两面间有共同算子范数上盖。先在实际格上给两面图样，预留至窗支撑一单位的缓冲，内点磁化由[小盒上盖](magnetic.md#小盒与边界费用)控制，故绝对条件均值受测试的固定一阶积分上盖。对两端用条件 Cauchy，外腿的二次均方由对应站镜反射二点给出。先固定摆放方式再送格距，使用极限二点的高质量支撑。这只沿固定格轴进行，时间方向变换先在连续极限中按欧氏协变把所有位置和窗一起旋转到该轴，测试半范数上盖不变。

若相邻时间差都足够大，两段给出 $e^{-m_* d}$ 乘固定常数。若一侧时间差有界，把这两窗作为一组，二次范数由四阶矩固定上盖，另一腿仍给所需指数。均有界时直接用局部矩。三阶恰是各自居中后的三点积，故没有额外的真空项。平移微分只换动相应测试，证明 (2)。

## 恢复原函数

令 $G$ 为 $D^{-1}$ 的卷积核，以 $Y_\mu(x)=e^{-\mu |x|}/(4\pi |x|)$ 记三维 Yukawa 核。则
$$
      G=Y_{\mu_1}*\cdots*Y_{\mu_k}
        =\sum_j c_j Y_{\mu_j},\qquad
          c_j=\prod_{i\ne j}(\mu_i^2-\mu_j^2)^{-1}.
$$
因此 $G\ge0$，$c_1>0$，$G(x)\le C|x|^{-1}e^{-m|x|}$。在三位置变量上分别卷积，
$$
          U_f(\mathbf x)=\int W_f(\mathbf z)
                                  \prod_i G(x_i-z_i)\,d^9z .
 \tag{3}
$$
这由温和分布 Fourier 乘子求逆成立，因为各实频率上分母无零，逆核可积。函数绝对积分也由 (2) 和 $G$ 上盖可知。

三点 Fermat 长度 $\mathcal S(\mathbf z)$ 至多 $\sqrt3$ 倍直径。取重心，三枚到重心距离的平方和等于三边平方和的三分之一，再用 Cauchy。又
$$
          \mathcal S(\mathbf x)
               \le \mathcal S(\mathbf z)+\sum_i|x_i-z_i|.
$$
对任意小 $\epsilon>0$，由 (2)–(3) 得
$$
            |U_f(\mathbf x)|\le C_{\epsilon,f}
                           e^{-(m-\epsilon)\mathcal S(\mathbf x)} .
 \tag{4}
$$
事实上取出此指数后，三份 $G$ 各还保留可积上盖 $C |x|^{-1}e^{-\epsilon |x|}$，$W_f$ 也有严格直径余量。配合[三点稿 (3)](three.md)即证 (1)。

## 复动量域

取 $p_i\in\mathbb C^3$、$\sum p_i=0$，平方和内积均按双线性。在 $x_3=0$ 的六维相对位置取 Laplace 变换，以 $e^{p_1\cdot x_1+p_2\cdot x_2}$ 作权，原三点和去低极点三点的变换分别为 $\mathcal U_f,\mathcal W_f$。因
$$
       \operatorname{Re}\sum_i p_i\cdot x_i
                  \le (\max_i|\operatorname{Re}p_i|)\mathcal S(\mathbf x),
$$
(4) 给 $\max|\operatorname{Re}p_i|<m$ 内的绝对收敛。(2) 给 $\mathcal W_f$ 在更大区域 $\max|\operatorname{Re}p_i|<m_*/\sqrt3$ 内全纯，且对该管的实部紧段，在六维虚方向随任意反幂下降，用 (2) 的全部偏导分部积分。由 (3)，
$$
      \mathcal U_f(\mathbf p)=
       \frac{\mathcal W_f(\mathbf p)}
            {\prod_{i=1}^3\prod_{j=1}^k(\mu_j^2-p_i^2)} .
 \tag{5}
$$
在较大管内取稍小正余量避开其它低质量极点，得三枚最低壳的联合亚纯延拓。特别允许等边形 $p_i=m n_i$、$|n_i|=1,\ \sum n_i=0$，附近可能出现的极点只在三枚 $p_i^2=m^2$ 上。下页检验该三重系数不能为零。
