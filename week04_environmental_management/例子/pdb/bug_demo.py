import torch


def calc_mean_pixel(batch_imgs):
    # 计算批量图片像素均值，预期输出单个数字
    total = 0
    for img in batch_imgs:
        # Bug：此处取了维度0，错误把通道数当成像素总和累加
        import pdb

        pdb.set_trace()
        pixel_sum = img.shape[0]
        total = total + pixel_sum
    # Bug：除以图片通道数，不是图片总像素数量
    mean = total / img.shape[0]
    return mean


if __name__ == "__main__":
    # 构造2张3通道2x2图片，正确总像素=2*3*2*2=24
    # 正确均值：(24 / 2) = 12
    imgs = [torch.randn(3, 2, 2), torch.randn(3, 2, 2)]
    res = calc_mean_pixel(imgs)
    print("图片像素均值：", res)
